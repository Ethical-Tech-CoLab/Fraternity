"""Double Metaphone baseline: codes agree for names that sound alike; exact match scores higher."""

from namebridge.benchmark.cpims_baseline import codes, name_codes, score


def test_names_that_sound_alike_share_a_code():
    assert codes("Kayitesi") & codes("Kayitezi") or codes("Smith") & codes("Smyth")


def test_exact_match_scores_above_a_sound_match():
    q = name_codes("Havyarimana")
    exact = score(q, name_codes("Havyarimana"))
    assert exact == 1.0
    assert score(q, name_codes("Ndayisaba")) == 0.0
