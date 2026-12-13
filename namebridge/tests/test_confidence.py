import pytest

from namebridge.confidence import ConfidenceError, Register


def test_self_stated_and_model_estimates_start_low():
    r = Register()
    assert r.add("c1", "region", "Region A", "self_stated", "cw1") == "low"
    assert r.add("c1", "age", 40, "model_estimate", "cw1") == "low"


def test_document_starts_medium():
    r = Register()
    assert r.add("c1", "name", "Temmoh Dunven", "document", "cw1") == "medium"


def test_raising_needs_an_evidence_reference_and_is_logged():
    r = Register()
    r.add("c1", "region", "Region A", "self_stated", "cw1")
    with pytest.raises(ConfidenceError):
        r.raise_level("c1", "region", "", "cw1")
    assert r.raise_level("c1", "region", "FILE-0017", "cw1") == "medium"
    assert r.log[-1]["action"] == "raised" and r.log[-1]["detail"] == "FILE-0017"


def test_levels_cannot_go_above_high_and_contest_lowers_with_reason():
    r = Register()
    r.add("c1", "name", "X", "document", "cw1")
    r.raise_level("c1", "name", "REF-1", "cw1")
    with pytest.raises(ConfidenceError):
        r.raise_level("c1", "name", "REF-2", "cw1")
    assert r.contest("c1", "name", "document disputed", "cw1") == "medium"
    with pytest.raises(ConfidenceError):
        r.contest("c1", "name", "", "cw1")


def test_level_affects_order_only_and_public_view_hides_values_and_references():
    r = Register()
    r.add("c1", "region", "Region A", "self_stated", "cw1")
    r.raise_level("c1", "region", "FILE-9", "cw1")
    assert r.weight("c1", "region") == 0.5
    view = r.public_view("c1")
    assert view == {"region": "medium"}
    assert "Region A" not in str(view) and "FILE-9" not in str(view)


def test_unknown_source_is_refused():
    with pytest.raises(ConfidenceError):
        Register().add("c1", "x", "v", "rumour", "cw1")
