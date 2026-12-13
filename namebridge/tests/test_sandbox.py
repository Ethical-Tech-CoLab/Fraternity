import pytest

from namebridge.sandbox import Sandbox, SandboxError

CW = {"id": "cw-1", "role": "caseworker"}
PUBLIC = {"id": "anon", "role": "public"}
POP = [(1, "Temmoh Dunven"), (2, "Temmo Dunven"), (3, "Samo Undven")]


def test_only_caseworkers_may_use_it():
    with pytest.raises(SandboxError):
        Sandbox(POP, PUBLIC)


def test_profiles_must_be_declared_synthetic():
    sb = Sandbox(POP, CW)
    with pytest.raises(SandboxError):
        sb.create_profile("p1", "Temmoh Dunven", 40, "Region A", synthetic=False)
    with pytest.raises(SandboxError):
        sb.create_profile("p1", "Temmoh Dunven", 40, "Region A", synthetic="yes")


def test_shortlist_is_labelled_synthetic_and_shows_levels_not_values():
    sb = Sandbox(POP, CW)
    sb.create_profile("p1", "Temmoh Dunven", 40, "Region A", synthetic=True)
    out = sb.shortlist_for("p1", k=2)
    assert out["label"] == "SYNTHETIC"
    assert out["confidence"] == {"name": "low", "region": "low", "age": "low"}
    assert "Region A" not in str(out["confidence"])


def test_simulated_confirmation_raises_level_with_a_label():
    sb = Sandbox(POP, CW)
    sb.create_profile("p1", "Temmoh Dunven", 40, "Region A", synthetic=True)
    assert sb.confirm("p1", "region", "DEMO-1") == "medium"
    assert sb.shortlist_for("p1")["confidence"]["region"] == "medium"
    assert sb.register.log[-1]["detail"] == "SIMULATED:DEMO-1"


def test_unknown_profile_is_refused():
    with pytest.raises(SandboxError):
        Sandbox(POP, CW).shortlist_for("nobody")
