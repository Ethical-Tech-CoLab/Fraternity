"""Match decisions, challenge and correction (synthetic). Week 9; CONCEPT-IDEA §8 control 9."""

import pytest

from namebridge.access import AccessDenied, AuditLog, verify_log
from namebridge.corrections import DecisionLog

CW = {"id": "u-cw", "role": "caseworker"}
ADV = {"id": "u-adv", "role": "advocate"}


@pytest.fixture
def log(tmp_path):
    return DecisionLog(tmp_path / "decisions.jsonl")


def test_a_name_alone_never_confirms(log):
    with pytest.raises(ValueError):
        log.decide(CW, "d1", ["c1", "c2"], "confirmed", evidence=["name"], reason="same name")
    log.decide(CW, "d1", ["c1", "c2"], "confirmed", evidence=["name", "place"], reason="same village")
    assert log.state()["d1"]["decision"] == "confirmed"


def test_only_caseworkers_decide_and_a_reason_is_required(log):
    with pytest.raises(AccessDenied):
        log.decide(ADV, "d1", ["c1", "c2"], "candidate", reason="x")
    with pytest.raises(ValueError):
        log.decide(CW, "d1", ["c1", "c2"], "candidate", reason="  ")


def test_a_challenge_and_a_reversal_are_kept_not_overwritten(log, tmp_path):
    log.decide(CW, "d1", ["c1", "c2"], "confirmed", evidence=["date_of_birth"], reason="dates agree")
    log.challenge(CW, "d1", "the date came from a clerk's estimate")
    log.reverse(CW, "d1", "possible", evidence=["place"], reason="estimate is not a fact")
    assert log.state()["d1"]["decision"] == "possible"
    entries = AuditLog(tmp_path / "decisions.jsonl").entries()
    assert [e["event"] for e in entries] == ["decision", "challenge", "reversal"]  # nothing removed
    assert verify_log(tmp_path / "decisions.jsonl") == (True, None)


def test_a_reversal_reaches_the_decisions_that_depended_on_it(log):
    log.decide(CW, "d1", ["c1", "c2"], "confirmed", evidence=["place"], reason="same place")
    log.decide(CW, "d2", ["c2", "c3"], "candidate", reason="linked to d1", depends_on=["d1"])
    log.reverse(CW, "d1", "rejected", reason="wrong person")
    state = log.state()
    assert state["d2"]["status"] == "needs_review"
    assert state["d1"]["decision"] == "rejected"
