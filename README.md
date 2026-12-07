# HEP Alignment Scoring

A Python implementation of the HEP score for scoring the columns of a
multiple sequence alignment (MSA). It reads an aligned FASTA file, scores
every column, and writes the per-column scores to CSV.

The score is a conservation-style measure built on the Amino Acid Class
Hierarchy (AACH): residues that fall in the same branch of the hierarchy
count as more similar than residues from distant branches, so a column of
mixed-but-related residues scores higher than a column of unrelated ones.

## How the score works

For each alignment column (`compute_cscore` in `scoring.py`):

1. Residues in the column are counted; gaps and unknown characters are
   skipped for counting, but gaps still count toward the column size
   (`k_total`), following the published definition.
2. Counts are propagated up the AACH tree (`aach_tree.py`), which encodes
   the 20 amino acids as leaves — each with a cardinality — grouped under
   internal nodes across five levels, up to a single root.
3. At each tree level, the nodes present form a partition of the column's
   residues. A level contributes `Σ (count − 1) ^ cardinality / level`
   over its nodes with count > 1.
4. The summed numerator is normalized by
   `(k_total − 1) ^ Γ`, where `Γ` is the largest cardinality among the
   residues observed in the column.

Edge cases: a homogeneous, gap-free column scores exactly 1.0; an all-gap
column scores 0.0.

The implementation was validated against the published reference values
(Table III of the source paper), including the gap/indel handling, and was
run over a set of roughly 400 alignments.

## Usage

```bash
# Score one aligned FASTA file
python scoring.py path/to/alignment.fasta

# Score every .fasta file in ./msa_files/
python scoring.py
```

Each input produces one CSV in `msa_csvs/`, named after the input file,
with one row per column: `score, name, sequence` (the column's residues).

The scoring functions can also be imported:

```python
from scoring import read_fasta, score_alignment_columns

seqs = read_fasta("alignment.fasta")
results = score_alignment_columns(seqs)  # [(index, column_string, score), ...]
```

## Requirements

Python 3. Standard library only — no third-party packages.

## Files

- `scoring.py` — FASTA reading, the HEP column score, CSV export, CLI.
- `aach_tree.py` — the Amino Acid Class Hierarchy tree data (levels,
  cardinalities, parent/children) used by the score.
