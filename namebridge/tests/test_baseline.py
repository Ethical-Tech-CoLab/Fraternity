"""Name-only baseline v0: ranking and blocking (not the CPIMS+ baseline)."""

from namebridge.benchmark.baseline import build_index, rank


def test_closest_name_ranks_first_and_blocking_needs_a_shared_token():
    records = [("r1", "p1", "Havyarimana Jean"), ("r2", "p2", "Ndayisaba Marie"), ("r3", "p3", "Havyarimana Jeanne")]
    index = build_index(records)
    top = rank("Havyarimana Jean", records, index, k=3)
    assert top[0] == "r1"
    assert "r2" not in top  # shares no token, so it is never a candidate
    assert set(top) == {"r1", "r3"}


def test_short_tokens_do_not_block():
    records = [("r1", "p1", "Jo Ana")]
    assert rank("Jo", records, build_index(records)) == []
