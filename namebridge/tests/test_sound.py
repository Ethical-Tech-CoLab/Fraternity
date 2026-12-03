"""Sound reading and comparison (CONCEPT-IDEA §5.4A). Pack data from data/packs."""

import json
from pathlib import Path

import pytest

from namebridge.sound import read_sounds, sound_similarity

PACK = json.loads((Path(__file__).resolve().parents[1] / "data" / "packs" / "rw-kiny-2026.1.json").read_text(encoding="utf-8"))


def test_spelling_is_read_as_its_sound_and_the_rule_is_kept():
    seq = read_sounds("Chema", PACK, writer_language="fr")
    assert seq[0][0] == "/ʃ/"
    assert seq[0][1] == "fr:ch"


def test_different_spellings_of_one_sound_are_the_same_sounds():
    assert sound_similarity("Chema", "Shema", PACK, writer_a="fr", writer_b="en") == 1.0


def test_a_confused_pair_costs_less_than_a_different_sound():
    confused = sound_similarity("Rukundo", "Lukundo", PACK)
    different = sound_similarity("Rukundo", "Mukundo", PACK)
    assert 0.9 < confused < 1.0
    assert different < confused


@pytest.mark.parametrize("a,b", [("Havyarimana", "Havyarimana"), ("", "")])
def test_identical_names_score_one(a, b):
    assert sound_similarity(a, b, PACK) == 1.0
