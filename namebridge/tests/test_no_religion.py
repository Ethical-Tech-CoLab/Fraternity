"""No religion data is held or shown (decided by the user, 3 Dec 2026; no legal advice is being taken).

Checks only counts and field names, never the values, so the test itself shows no religion data.
"""

import glob
import re
from pathlib import Path

import pytest

from namebridge.schema import _is_forbidden

ROOT = Path(__file__).resolve().parents[1]
LABEL = re.compile(r"\b(muslim|musulman\w*|islam\w*)\b", re.IGNORECASE)


@pytest.mark.parametrize("key", ["religion", "faith", "muslim_name", "islamic_group", "religious_affiliation"])
def test_religion_fields_are_refused(key):
    assert _is_forbidden(key)


def _strings(obj):
    if isinstance(obj, dict):
        for v in obj.values():
            yield from _strings(v)
    elif isinstance(obj, list):
        for x in obj:
            yield from _strings(x)
    elif isinstance(obj, str):
        yield obj


def test_no_religion_label_in_data():
    import json
    found = 0
    for f in glob.glob(str(ROOT / "data" / "**" / "*.json*"), recursive=True):
        p = Path(f)
        text = p.read_text(encoding="utf-8")
        if p.suffix == ".jsonl":
            docs = [json.loads(line) for line in text.splitlines() if line.strip()]
        else:
            docs = [json.loads(text)]
        for doc in docs:
            found += sum(1 for s in _strings(doc) if LABEL.search(s))
    assert found == 0, f"{found} religion label(s) in data; they must be removed, not shown"
