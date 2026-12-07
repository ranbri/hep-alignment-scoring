AACH_TREE = {
    # ===== Leaves (level 1) with cardinalities =====
    "C": {"level": 1, "cardinality": 13, "parent": "f", "children": []},
    "I": {"level": 1, "cardinality": 8,  "parent": "a", "children": []},
    "V": {"level": 1, "cardinality": 8,  "parent": "a", "children": []},
    "L": {"level": 1, "cardinality": 8,  "parent": "b", "children": []},
    "M": {"level": 1, "cardinality": 9,  "parent": "b", "children": []},
    "F": {"level": 1, "cardinality": 10, "parent": "d", "children": []},
    "W": {"level": 1, "cardinality": 15, "parent": "d", "children": []},
    "Y": {"level": 1, "cardinality": 11, "parent": "d", "children": []},
    "H": {"level": 1, "cardinality": 12, "parent": "e", "children": []},
    "N": {"level": 1, "cardinality": 10, "parent": "l", "children": []},
    "D": {"level": 1, "cardinality": 10, "parent": "l", "children": []},
    "E": {"level": 1, "cardinality": 10,  "parent": "k", "children": []},
    "Q": {"level": 1, "cardinality": 9,  "parent": "o", "children": []},
    "K": {"level": 1, "cardinality": 9,  "parent": "n", "children": []},
    "R": {"level": 1, "cardinality": 9,  "parent": "n", "children": []},
    "S": {"level": 1, "cardinality": 8,  "parent": "i", "children": []},
    "T": {"level": 1, "cardinality": 9,  "parent": "i", "children": []},
    "A": {"level": 1, "cardinality": 8,  "parent": "h", "children": []},
    "G": {"level": 1, "cardinality": 10, "parent": "h", "children": []},
    "P": {"level": 1, "cardinality": 11, "parent": "j", "children": []},

    # ===== Internal nodes with (level, cardinality) and explicit parents/children =====
    # Left block
    "a": {"level": 2, "cardinality": 4, "parent": "c", "children": ["I", "V"]},
    "b": {"level": 2, "cardinality": 3, "parent": "c", "children": ["L", "M"]},
    "c": {"level": 3, "cardinality": 2, "parent": "f", "children": ["a", "b"]},
    "d": {"level": 2, "cardinality": 3, "parent": "e", "children": ["F", "W", "Y"]},
    "e": {"level": 3, "cardinality": 2, "parent": "X", "children": ["d", "H"]},
    "f": {"level": 4, "cardinality": 1, "parent": "X", "children": ["c", "C"]},

    # Center block
    "l": {"level": 2, "cardinality": 3, "parent": "m", "children": ["N", "D"]},
    "k": {"level": 2, "cardinality": 3, "parent": "m", "children": ["E"]},
    "o": {"level": 2, "cardinality": 3, "parent": "p", "children": ["Q"]},
    "n": {"level": 2, "cardinality": 3, "parent": "p", "children": ["K", "R"]},
    "m": {"level": 3, "cardinality": 2, "parent": "r", "children": ["l", "k"]},
    "p": {"level": 3, "cardinality": 2, "parent": "r", "children": ["o", "n"]},
    "r": {"level": 4, "cardinality": 1, "parent": "X", "children": ["m", "p"]},

    # Right block
    "i": {"level": 2, "cardinality": 3, "parent": "j", "children": ["S", "T"]},
    "h": {"level": 2, "cardinality": 2, "parent": "j", "children": ["A", "G"]},
    "j": {"level": 3, "cardinality": 1, "parent": "X", "children": ["i", "h", "P"]},

    # Root
    "X": {"level": 5, "cardinality": 0, "parent": None, "children": ["f", "e", "r", "j"]},
}