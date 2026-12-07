"""Spelling-tolerant blocking: one or two letters more, less, or changed still find the name."""

from namebridge.fuzzy import FuzzyIndex, edit_distance


def test_edit_distance():
    assert edit_distance("maria", "mariah") == 1
    assert edit_distance("maria", "mary") == 2
    assert edit_distance("maria", "jide") == 5


def test_one_and_two_letter_variants_are_found_and_unrelated_names_are_not():
    idx = FuzzyIndex({"r1": ["maria"], "r2": ["jide"], "r3": ["mariyah"]}, max_edits=2)
    assert "r1" in idx.lookup(["mariah"])        # one letter more
    assert "r1" in idx.lookup(["mria"])          # one letter missing
    assert "r2" not in idx.lookup(["mariah"])    # unrelated
    assert "r3" in idx.lookup(["maria"])         # two letters more
