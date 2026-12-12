"""Local pair view: minimum fields only, sensitive values absent, decision state shown, text escaped."""

import json
from datetime import date

import pytest

from namebridge.access import AuditLog, CaseStore
from namebridge.case_view import render_pair
from namebridge.corrections import DecisionLog

CW = {"id": "u-cw", "role": "caseworker"}
ADV = {"id": "u-cw-view", "role": "caseworker"}  # advocates read no cases (audit item 2)
SECRET = "000-synthetic-contact"


def observed(oid, text):
    return {"id": oid, "observed_full_name": text, "observed_script": "latin", "source_type": "form",
            "source_field_label": "name", "source_order": "as_observed", "written_by": "self"}


def case(cid, names):
    return {"id": cid, "lawful_basis": "public_interest", "sharing": "caseworker_only",
            "protected_flags": [], "route": "ordinary", "other_names_used": [],
            "possible_name_change": False, "created_at": "2026-11-01", "retain_until": "2027-12-03",
            "subject_is_minor": False,
            "observed_names": [observed(f"{cid}-n{i}", n) for i, n in enumerate(names)]}


@pytest.fixture
def setup(tmp_path):
    store = CaseStore(log=AuditLog(tmp_path / "audit.jsonl"), today=date(2026, 12, 3))
    a = case("c-a", ["<script>alert(1)</script>"])
    a["contacts"] = [{"phone": SECRET}]
    store.add(CW, a)
    store.add(CW, case("c-b", ["Havyarimana"]))
    decisions = DecisionLog(tmp_path / "decisions.jsonl")
    decisions.decide(CW, "d1", ["c-a", "c-b"], "candidate", reason="same place")
    decisions.decide(CW, "d2", ["c-a", "c-b"], "insufficient_evidence", evidence=["place"], reason="check later")
    decisions.reverse(CW, "d2", "rejected", reason="wrong person")
    return store, decisions


def test_sensitive_values_are_not_in_the_page(setup):
    store, decisions = setup
    page = render_pair(store, decisions, ADV, ["c-a", "c-b"])
    assert SECRET not in page
    assert "1 sensitive field" in page


def test_names_are_escaped(setup):
    store, decisions = setup
    page = render_pair(store, decisions, CW, ["c-a", "c-b"])
    assert "<script>alert(1)</script>" not in page
    assert "&lt;script&gt;" in page


def test_decision_status_is_shown(setup):
    store, decisions = setup
    page = render_pair(store, decisions, CW, ["c-a", "c-b"])
    assert "reversed-to-rejected" in page and "candidate" in page
