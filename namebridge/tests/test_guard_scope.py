"""Guards added after the 12 Dec 2026 audit.

1. Religion words do not appear as labels in the code outside the schema rules that forbid them (audit item 9).
2. Rankings break ties with the neutral hash, never the record id (the 7 Dec leak; audit item 10).
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "src" / "namebridge"
RELIGION = re.compile(r"\b(christian\w*|muslim\w*|musulman\w*|islam\w*)\b", re.IGNORECASE)


def test_no_religion_words_in_code_outside_schema_rules():
    hits = []
    for path in ROOT.rglob("*.py"):
        if "schema" in path.parts:
            continue  # the schema lists the forbidden keys on purpose
        for n, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if RELIGION.search(line):
                hits.append(f"{path.relative_to(ROOT)}:{n}: {line.strip()[:100]}")
    assert not hits, "religion words in code (use neutral wording):\n" + "\n".join(hits)


def test_rankings_use_neutral_tie_break():
    from namebridge.benchmark.baseline import build_index, rank

    # Two records with identical names. An id tie-break would always put the lower id first.
    records = [(1, "p", "Temmoh Dunven"), (2, "p", "Temmoh Dunven")]
    index = build_index(records)
    orders = {tuple(rank(f"Temmoh Dunven {k}", records, index, k=2)) for k in range(40)}
    assert len(orders) > 1, "ties are always resolved by record id"
