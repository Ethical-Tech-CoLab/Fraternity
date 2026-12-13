from namebridge.shortlist import DEFAULT_K, NOTICE, shortlist


RECORDS = [(1, "Temmoh Dunven"), (2, "Temmo Dunven"), (3, "Samo Undven"), (4, "Ketem Duntorsum")]


def test_default_size_is_twenty_and_only_token_sharing_records_count():
    out = shortlist("Temmoh Dunven", RECORDS)
    assert DEFAULT_K == 20
    # Only records sharing a token with the query are candidates ("Temmo Dunven" and "Temmoh Dunven").
    assert {lead["record_id"] for lead in out["leads"]} == {1, 2}


def test_best_first_and_labelled_unconfirmed():
    out = shortlist("Temmoh Dunven", RECORDS, k=2)
    assert out["status"] == "unconfirmed_lead"
    assert out["notice"] == NOTICE
    scores = [lead["order_score"] for lead in out["leads"]]
    assert scores == sorted(scores, reverse=True)
    assert out["leads"][0]["record_id"] == 1


def test_no_identity_or_contact_fields():
    out = shortlist("Temmoh Dunven", RECORDS)
    for lead in out["leads"]:
        assert set(lead) == {"rank", "record_id", "order_score"}


def test_k_must_be_positive():
    import pytest
    with pytest.raises(ValueError):
        shortlist("x", RECORDS, k=0)


def test_confidence_weight_moves_order_but_never_removes_a_candidate():
    base = shortlist("Temmoh Dunven", RECORDS)
    boosted = shortlist("Temmoh Dunven", RECORDS, claim_weights={2: 1.0})
    assert {l["record_id"] for l in base["leads"]} == {l["record_id"] for l in boosted["leads"]}
    assert boosted["leads"][0]["record_id"] in {1, 2}


def test_without_weights_the_order_is_the_name_only_order():
    assert shortlist("Temmoh Dunven", RECORDS) == shortlist("Temmoh Dunven", RECORDS, claim_weights={})
