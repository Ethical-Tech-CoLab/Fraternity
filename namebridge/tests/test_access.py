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


def observed(oid, text):
    return {"id": oid, "observed_full_name": text, "observed_script": "latin", "source_type": "form",
            "source_field_label": "name", "source_order": "as_observed", "written_by": "self"}


def case(cid, names, flags=(), route="ordinary", retain_until="2027-12-03", minor=False):
    return {"id": cid, "lawful_basis": "public_interest", "sharing": "caseworker_only",
            "protected_flags": list(flags), "route": route, "other_names_used": [],
            "possible_name_change": False, "created_at": "2026-11-01", "retain_until": retain_until,
            "subject_is_minor": minor,
            "observed_names": [observed(f"{cid}-n{i}", n) for i, n in enumerate(names)]}


@pytest.fixture
def store(tmp_path):
    s = CaseStore(log=AuditLog(tmp_path / "audit.jsonl"), today=TODAY)
    for c in [
        case("c-ordinary", ["Havyarimana"]),
        case("c-minor", ["Havyarimana"], flags=["minor"], route="protected", minor=True),
        case("c-expired", ["Havyarimana"], retain_until="2026-11-30"),
    ]:
        s.add(CASEWORKER, c)
    return s


def test_protected_case_never_in_ordinary_search(store):
    # A flagged synthetic case with the same name must not appear, for any role that can search.
    with pytest.raises(AccessDenied):  # SCOPE §2: advocates are not search users
        store.search(ADVOCATE, "havyarimana")
    assert store.search(CASEWORKER, "havyarimana") == ["c-ordinary"]


def test_public_cannot_search_or_read(store):
    with pytest.raises(AccessDenied):
        store.search(PUBLIC, "havyarimana")
    with pytest.raises(AccessDenied):
        store.read(PUBLIC, "c-ordinary", "tracing")


def test_advocate_reads_no_cases(store):
    # SCOPE §2 does not list advocates as users; the advocate role is refused on ordinary and protected cases.
    for cid in ("c-ordinary", "c-minor"):
        with pytest.raises(AccessDenied):
            store.read(ADVOCATE, cid, "tracing")


def test_caseworker_reads_protected_only_with_a_purpose(store):
    assert store.read(CASEWORKER, "c-minor", "family_restoration")["id"] == "c-minor"
    with pytest.raises(AccessDenied):
        store.read(CASEWORKER, "c-minor", "curiosity")  # not an allowed purpose


def test_expired_case_cannot_be_read_or_searched(store):
    with pytest.raises(AccessDenied):
        store.read(CASEWORKER, "c-expired", "tracing")
    assert "c-expired" not in store.search(CASEWORKER, "havyarimana")


def test_every_attempt_is_logged_with_ids_only(store, tmp_path):
    store.read(CASEWORKER, "c-ordinary", "tracing")
    with pytest.raises(AccessDenied):
        store.read(ADVOCATE, "c-minor", "tracing")
    entries = AuditLog(tmp_path / "audit.jsonl").entries()
    reads = [e["outcome"] for e in entries if e["action"] == "read"]
    assert reads == ["allowed", "refused"]
    raw = (tmp_path / "audit.jsonl").read_text(encoding="utf-8")
    assert "Havyarimana" not in raw  # the log never copies case data


def test_log_chain_verifies_and_detects_edits(store, tmp_path):
    store.read(CASEWORKER, "c-ordinary", "tracing")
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
    store.read(CASEWORKER, "c-ordinary", "tracing")
    store.read(CASEWORKER, "c-ordinary", "tracing")
    path = tmp_path / "audit.jsonl"
    lines = path.read_text(encoding="utf-8").splitlines()
    path.write_text(lines[1] + "\n", encoding="utf-8")  # drop the first entry
    ok, _ = verify_log(path)
    assert ok is False


def test_add_is_validated_and_caseworker_only(store):
    with pytest.raises(AccessDenied):
        store.add(ADVOCATE, case("c-x", ["Ndayisaba"]))
    bad = case("c-bad", ["Ndayisaba"])
    bad["lawful_basis"] = "curiosity"
    with pytest.raises(ValueError):
        store.add(CASEWORKER, bad)
    assert "c-bad" not in store.cases


def test_minor_without_flag_is_refused(store):
    bad = case("c-minor2", ["Ndayisaba"], minor=True)  # no 'minor' flag, ordinary route
    with pytest.raises(ValueError):
        store.add(CASEWORKER, bad)


def test_observed_name_fields_are_validated(store):
    bad = case("c-name", ["Ndayisaba"])
    bad["observed_names"][0].pop("source_type")
    with pytest.raises(ValueError):
        store.add(CASEWORKER, bad)


def test_delete_needs_caseworker_and_an_allowed_reason(store):
    with pytest.raises(AccessDenied):
        store.delete(ADVOCATE, "c-ordinary", "subject request")
    with pytest.raises(AccessDenied):
        store.delete(CASEWORKER, "c-ordinary", "curiosity")
    store.delete(CASEWORKER, "c-ordinary", "subject request")
    assert "c-ordinary" not in store.cases


def test_purge_removes_only_expired_cases(store):
    gone = store.purge_expired(CASEWORKER)
    assert gone == ["c-expired"]
    assert set(store.cases) == {"c-ordinary", "c-minor"}
    with pytest.raises(AccessDenied):
        store.purge_expired(ADVOCATE)


def test_deleted_content_is_not_in_the_log(store, tmp_path):
    store.delete(CASEWORKER, "c-ordinary", "subject request")
    raw = (tmp_path / "audit.jsonl").read_text(encoding="utf-8")
    assert "Havyarimana" not in raw
    assert verify_log(tmp_path / "audit.jsonl") == (True, None)


def test_cases_survive_a_restart_and_deletions_are_kept(tmp_path):
    path = tmp_path / "cases.jsonl"
    log = AuditLog(tmp_path / "audit.jsonl")
    s = CaseStore(log=log, today=TODAY, path=path)
    s.add(CASEWORKER, case("c-ordinary", ["Havyarimana"]))
    s.add(CASEWORKER, case("c-minor", ["Havyarimana"], flags=["minor"], route="protected", minor=True))
    s.delete(CASEWORKER, "c-ordinary", "subject request")
    again = CaseStore(log=log, today=TODAY, path=path)
    assert set(again.cases) == {"c-minor"}  # the deletion is durable
    assert again.search(CASEWORKER, "havyarimana") == []  # protected: never in an ordinary search
    assert oct(path.stat().st_mode & 0o777) == "0o600"


def test_a_damaged_stored_case_is_refused_on_load(tmp_path):
    path = tmp_path / "cases.jsonl"
    bad = case("c-bad", ["Havyarimana"])
    bad["lawful_basis"] = "curiosity"
    path.write_text(json.dumps(bad) + "\n", encoding="utf-8")
    with pytest.raises(ValueError):
        CaseStore(log=AuditLog(tmp_path / "audit.jsonl"), today=TODAY, path=path)


def test_reviewer_sees_only_the_minimum_and_sensitive_fields_open_one_by_one(tmp_path):
    s = CaseStore(log=AuditLog(tmp_path / "audit.jsonl"), today=TODAY)
    c = case("c-ord2", ["Havyarimana"])
    c["contacts"] = [{"phone": "000-synthetic"}]
    s.add(CASEWORKER, c)
    view = s.view_minimum(CASEWORKER, "c-ord2", "tracing")
    assert "contacts" not in view and view["names"] == ["Havyarimana"]
    with pytest.raises(AccessDenied):
        s.open_sensitive(ADVOCATE, "c-ord2", "contacts", "tracing", "needed")
    with pytest.raises(AccessDenied):
        s.open_sensitive(CASEWORKER, "c-ord2", "contacts", "tracing", "   ")  # a reason is required
    assert s.open_sensitive(CASEWORKER, "c-ord2", "contacts", "tracing", "confirm the family contact")
    raw = (tmp_path / "audit.jsonl").read_text(encoding="utf-8")
    assert '"action": "open"' in raw and "000-synthetic" not in raw  # logged, the value is not


def test_read_returns_the_minimum_view_only(store):
    c = store.read(CASEWORKER, "c-ordinary", "family_restoration")
    assert "names" in c and "contacts" not in c and "observed_names" not in c


def test_identification_purpose_is_refused(store):
    # SCOPE §3 does not allow "identification"; §4 prohibits identity checks against a person's will.
    from namebridge.access import PURPOSES
    assert "identification" not in PURPOSES
    with pytest.raises(AccessDenied):
        store.read(CASEWORKER, "c-ordinary", "identification")
