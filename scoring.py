# ================= FASTA helpers (grouped) =================
from collections import defaultdict
from aach_tree import AACH_TREE
import csv
import os

def read_fasta(path: str):
    """Read sequences from a FASTA file. Returns a list of strings (one per sequence)."""
    seqs = []
    cur = []
    with open(path, 'r') as fh:
        for raw in fh:
            line = raw.strip()
            if not line:
                continue
            if line.startswith('>'):
                if cur:
                    seqs.append(''.join(cur))
                    cur = []
            else:
                cur.append(line)
    if cur:
        seqs.append(''.join(cur))
    return seqs


def _validate_alignment(seqs):
    """Ensure all sequences have the same length (aligned FASTA). Returns the length."""
    if not seqs:
        raise ValueError("FASTA contains no sequences.")
    L = len(seqs[0])
    for s in seqs:
        if len(s) != L:
            raise ValueError(f"Sequences have different lengths: {L} vs {len(s)}. Provide an aligned FASTA.")
    return L


def score_alignment_columns(seqs, print_columns: bool = True):
    """Score an aligned set of sequences column-by-column using compute_cscore."""
    L = _validate_alignment(seqs)
    results = []
    for i in range(L):
        # Build column including gaps
        col = [s[i] if i < len(s) else '-' for s in seqs]
        col_str = ''.join(col)
        score = compute_cscore(col_str)
        results.append((i, col_str, score))
        if print_columns:
            print(f"col {i}\t{col_str}\t{score:.4E}")
    return results


# ---------------- CSV Export helper ----------------
def write_csv_for_columns(results, csv_path: str):
    """Write (score, name, sequence) rows to CSV. Results is list of (index, col_str, score)."""
    os.makedirs(os.path.dirname(csv_path), exist_ok=True)
    with open(csv_path, 'w', newline='') as fh:
        writer = csv.writer(fh)
        writer.writerow(["score", "name", "sequence"])  # header
        for i, col_str, score in results:
            name = f"col_{i}"
            writer.writerow([f"{score:.4E}", name, col_str])


def score_fasta_file(path: str):
    """Score a FASTA file and write CSV output."""
    seqs = read_fasta(path)
    results = score_alignment_columns(seqs, print_columns=False)
    # Derive CSV path in msa_csvs with base name
    base = os.path.splitext(os.path.basename(path))[0]
    out_dir = os.path.join(os.path.dirname(__file__), "msa_csvs")
    csv_path = os.path.join(out_dir, f"{base}.csv")
    write_csv_for_columns(results, csv_path)
    print(f"[OK] Wrote {len(results)} rows -> {csv_path}")
    return results

# ============== End FASTA helpers (above scoring) ==============

def compute_cscore(column):
    counts = defaultdict(int)

    # Normalize input (keep gaps, uppercase residues)
    seq = [ch.upper() for ch in column]

    # Step 1: Count leaf residues (ignore gaps or unknowns)
    for res in seq:
        if res == '-' or res not in AACH_TREE:
            continue
        counts[res] += 1

    # k_total includes gaps (paper definition); k_residues excludes gaps
    k_total = len(seq)
    k_residues = sum(counts.values())

    # Not enough sequences overall
    if k_total <= 1:
        return 0.0

    # Homogeneous and gap-free column should be exactly 1
    if k_residues > 1 and ('-' not in seq) and len(counts) == 1:
        return 1.0

    # If there are no residues at all (all gaps), score is 0
    if k_residues == 0:
        return 0.0

    # Step 2: Propagate counts up the AACH tree (for per-level partitioning)
    propagated_counts = counts.copy()
    for res, cnt in counts.items():
        parent = AACH_TREE[res].get('parent')
        while parent:
            propagated_counts[parent] += cnt
            parent = AACH_TREE[parent].get('parent')

    # Step 3: Numerator - per-level partition sum (disjoint groups at each level)
    numerator = 0.0
    # Collect levels present among nodes encountered in this column
    levels_present = sorted({AACH_TREE[node].get('level', 1) for node in propagated_counts})
    for lvl in levels_present:
        # Nodes at this level form a partition of residues (no overlap in leaves)
        level_nodes = [node for node in propagated_counts if AACH_TREE[node].get('level', 1) == lvl]
        level_sum = 0.0
        for node in level_nodes:
            cnt = propagated_counts[node]
            if cnt > 1:
                c_j = AACH_TREE[node].get('cardinality', 1)
                level_sum += (cnt - 1) ** c_j
        if level_sum > 0:
            numerator += level_sum / lvl

    # Step 4: Γ_i - max cardinality among observed leaves (residue nodes only)
    max_cardinality = max(AACH_TREE[res].get('cardinality', 1) for res in counts)

    # Step 5: Normalize with k_total (includes gaps)
    denominator = (k_total - 1) ** max_cardinality
    if denominator == 0:
        return 0.0

    return numerator / denominator


if __name__ == "__main__":
    import sys
    import argparse

    parser = argparse.ArgumentParser(description="Compute HEP cScore per column from aligned FASTA and export CSV(s)")
    parser.add_argument("fasta", nargs="?", help="Path to aligned FASTA. If omitted, all .fasta in msa_files/ are processed.")
    args = parser.parse_args()

    # Resolve inputs
    if args.fasta:
        paths = [args.fasta]
    else:
        msa_dir = os.path.join(os.path.dirname(__file__), "msa_files")
        if not os.path.isdir(msa_dir):
            print(f"[ERROR] Folder not found: {msa_dir}")
            sys.exit(1)
        paths = [os.path.join(msa_dir, f) for f in os.listdir(msa_dir) if f.lower().endswith(".fasta")]
        if not paths:
            print(f"[ERROR] No .fasta files found in {msa_dir}")
            sys.exit(1)

    # Process each FASTA separately -> one CSV per FASTA in msa_csvs/
    for p in paths:
        try:
            score_fasta_file(p)
        except Exception as e:
            print(f"[ERROR] Failed {p}: {e}")
