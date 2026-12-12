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


# Labels: keys and short strings (identifiers, dataset ids, tags). Prose, which quotes sourced
# research, is not scanned. Allowlist: a token printed in a published source aggregate (CongoNames
# top-50 last tokens, count 38,045). It is a count of a source word, not a religion label; changing
# it would change the frozen benchmark (build/benchmark, FREEZE.json).
LABEL_TERMS = re.compile(r"christian|islam|muslim|musulman|faith|religio", re.IGNORECASE)
ALLOWED = {
    ("profiles/cd-congonames-2026.1.json", "christian"),  # source aggregate token (see above)
    ("benchmark/params-2026.1.json", "rec_christian_language_rate"),  # generator parameter; renaming changes the frozen benchmark
}
# Negative statements in profiles ("No ethnicity, clan or religion pattern"): these state that no such
# pattern is used, so they are not labels.
NEGATIONS = re.compile(r"^No ethnicity, clan( or tribe)? (or|and) religion", re.IGNORECASE)


def _keys_and_short_strings(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            yield k
            yield from _keys_and_short_strings(v)
    elif isinstance(obj, list):
        for x in obj:
            yield from _keys_and_short_strings(x)
    elif isinstance(obj, str) and len(obj) <= 80:
        yield obj


def test_no_religion_term_in_labels_or_ids():
    import json
    problems = []
    for f in glob.glob(str(ROOT / "data" / "**" / "*.json*"), recursive=True):
        p = Path(f)
        rel = p.relative_to(ROOT / "data").as_posix()
        text = p.read_text(encoding="utf-8")
        docs = [json.loads(l) for l in text.splitlines() if l.strip()] if p.suffix == ".jsonl" else [json.loads(text)]
        for doc in docs:
            for s in _keys_and_short_strings(doc):
                if LABEL_TERMS.search(s) and (rel, s) not in ALLOWED and not NEGATIONS.search(s):
                    problems.append(rel)
    assert not problems, f"religion term in labels/ids in {len(problems)} place(s): {sorted(set(problems))}"
