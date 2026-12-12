from namebridge.shortlist import DEFAULT_K, NOTICE, shortlist


RECORDS = [(1, "Temmoh Dunven"), (2, "Temmo Dunven"), (3, "Samo Undven"), (4, "Ketem Duntorsum")]


def test_default_size_is_twenty_and_capped_by_records():
    out = shortlist("Temmoh Dunven", RECORDS)
    assert DEFAULT_K == 20
    assert len(out["leads"]) == len(RECORDS)


def test_best_first_and_labelled_unconfirmed():
    out = shortlist("Temmoh Dunven", RECORDS, k=2)
    assert out["status"] == "unconfirmed_lead"
    assert out["notice"] == NOTICE
    scores = [lead["name_score"] for lead in out["leads"]]
    assert scores == sorted(scores, reverse=True)
    assert out["leads"][0]["record_id"] == 1


def test_no_identity_or_contact_fields():
    out = shortlist("Temmoh Dunven", RECORDS)
    for lead in out["leads"]:
        assert set(lead) == {"rank", "record_id", "name_score"}


def test_k_must_be_positive():
    import pytest
    with pytest.raises(ValueError):
        shortlist("x", RECORDS, k=0)
