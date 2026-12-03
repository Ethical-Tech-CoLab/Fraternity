"""Access control, protected routing, retention and the audit log (CONCEPT-IDEA.md §8).

Synthetic cases only. The checks are on routes and roles, not on matching.
"""

import json
from datetime import date

import pytest

from namebridge.access import AccessDenied, AuditLog, CaseStore, verify_log

TODAY = date(2026, 12, 3)
PUBLIC = {"id": "u-public", "role": "public"}
ADVOCATE = {"id": "u-advocate", "role": "advocate"}
CASEWORKER = {"id": "u-cw", "role": "caseworker"}


def case(cid, names, flags=(), route="ordinary", retain_until="2027-12-03"):
    return {"id": cid, "names": names, "protected_flags": list(flags), "route": route,
            "retain_until": retain_until, "created_at": "2026-11-01"}


@pytest.fixture
def store(tmp_path):
    cases = [
        case("c-ordinary", ["Havyarimana"]),
        case("c-minor", ["Havyarimana"], flags=["minor"], route="protected"),
        case("c-expired", ["Havyarimana"], retain_until="2026-11-30"),
    ]
    return CaseStore(cases, AuditLog(tmp_path / "audit.jsonl"), today=TODAY)


def test_protected_case_never_in_ordinary_search(store):
    # A flagged synthetic case with the same name must not appear, for any role that can search.
    assert store.search(ADVOCATE, "havyarimana") == ["c-ordinary"]
    assert store.search(CASEWORKER, "havyarimana") == ["c-ordinary"]


def test_public_cannot_search_or_read(store):
    with pytest.raises(AccessDenied):
        store.search(PUBLIC, "havyarimana")
    with pytest.raises(AccessDenied):
        store.read(PUBLIC, "c-ordinary", "tracing")


def test_advocate_reads_ordinary_but_not_protected(store):
    assert store.read(ADVOCATE, "c-ordinary", "tracing")["id"] == "c-ordinary"
    with pytest.raises(AccessDenied):
        store.read(ADVOCATE, "c-minor", "tracing")


def test_caseworker_reads_protected_only_with_a_purpose(store):
    assert store.read(CASEWORKER, "c-minor", "family_restoration")["id"] == "c-minor"
    with pytest.raises(AccessDenied):
        store.read(CASEWORKER, "c-minor", "curiosity")  # not an allowed purpose


def test_expired_case_cannot_be_read_or_searched(store):
    with pytest.raises(AccessDenied):
        store.read(CASEWORKER, "c-expired", "tracing")
    assert "c-expired" not in store.search(CASEWORKER, "havyarimana")


def test_every_attempt_is_logged_with_ids_only(store, tmp_path):
    store.read(ADVOCATE, "c-ordinary", "tracing")
    with pytest.raises(AccessDenied):
        store.read(ADVOCATE, "c-minor", "tracing")
    entries = AuditLog(tmp_path / "audit.jsonl").entries()
    assert [e["outcome"] for e in entries] == ["allowed", "refused"]
    raw = (tmp_path / "audit.jsonl").read_text(encoding="utf-8")
    assert "Havyarimana" not in raw  # the log never copies case data


def test_log_chain_verifies_and_detects_edits(store, tmp_path):
    store.read(ADVOCATE, "c-ordinary", "tracing")
    store.read(CASEWORKER, "c-minor", "family_restoration")
    path = tmp_path / "audit.jsonl"
    assert verify_log(path) == (True, None)
    lines = path.read_text(encoding="utf-8").splitlines()
    tampered = json.loads(lines[0])
    tampered["outcome"] = "refused"  # rewrite history
    lines[0] = json.dumps(tampered, sort_keys=True)
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    assert verify_log(path) == (False, 0)


def test_removing_an_entry_breaks_the_chain(store, tmp_path):
    store.read(ADVOCATE, "c-ordinary", "tracing")
    store.read(ADVOCATE, "c-ordinary", "tracing")
    path = tmp_path / "audit.jsonl"
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text(lines[1] + "\n", encoding="utf-8")  # drop the first entry
    ok, _ = verify_log(path)
    assert ok is False
