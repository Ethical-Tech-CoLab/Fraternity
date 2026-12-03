"""Strict IPA check for pack sound fields (week 7, task 1; CONCEPT-IDEA §5.4A)."""

import json
from pathlib import Path

import pytest

from namebridge.ipa import is_ipa_symbol, sound_errors

PACKS = Path(__file__).resolve().parents[1] / "data" / "packs"

# Known problems in the packs as they stand (3 Dec 2026): data for the pack authors to fix, not code.
# The test fails on any problem NOT in this list, so the list can only shrink.
KNOWN = {
    "bi-kirundi-2026.1: phoneme_inventory symbol 'prenasalised stops' is not strict IPA",
    "bi-kirundi-2026.1: spelling_conventions sound '(silent h)' is not strict IPA",
    "bi-kirundi-2026.1: spelling_conventions sound '(double letter)' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/rw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/rgw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/sw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/skw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/tw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/tkw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/mw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/vy/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/vz/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/nr/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/an/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/am/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/wi/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/rw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/gw/' is not strict IPA",
    "bi-kirundi-2026.1: listener_confusions sound '/j/ written y' is not strict IPA",
    "cd-swc-ln-2026.1: phoneme_inventory symbol 'prenasalised stops' is not strict IPA",
    "cd-swc-ln-2026.1: spelling_conventions sound '(silent h)' is not strict IPA",
    "cd-swc-ln-2026.1: spelling_conventions sound '(double letter)' is not strict IPA",
    "rw-kiny-2026.1: phoneme_inventory symbol 'prenasalised stops' is not strict IPA",
    "rw-kiny-2026.1: spelling_conventions sound '/ʃ/ after n' is not strict IPA",
    "rw-kiny-2026.1: spelling_conventions sound '(silent h)' is not strict IPA",
    "rw-kiny-2026.1: spelling_conventions sound '(double letter)' is not strict IPA",
    "rw-kiny-2026.1: listener_confusions sound '/sw/' is not strict IPA",
    "rw-kiny-2026.1: listener_confusions sound '/skw/' is not strict IPA",
    "rw-kiny-2026.1: listener_confusions sound '/tw/' is not strict IPA",
    "rw-kiny-2026.1: listener_confusions sound '/tkw/' is not strict IPA",
    "rw-kiny-2026.1: listener_confusions sound '/bw/' is not strict IPA",
    "rw-kiny-2026.1: listener_confusions sound '/mw/' is not strict IPA",
    "rw-kiny-2026.1: listener_confusions sound '/j/ written y' is not strict IPA",
}


@pytest.mark.parametrize("symbol", ["/ʃ/", "/tʃ/", "/ts/", "/pf/", "/ɲ/", "/ŋ/", "/mŋ/", "/ʃʲ/", "/c/"])
def test_real_ipa_is_accepted(symbol):
    assert is_ipa_symbol(symbol)


@pytest.mark.parametrize("symbol", ["/sw/", "/rw/", "/tw/", "/cy/", "/sh/", "prenasalised stops",
                                    "(silent h)", "/ʃ/ after n", "/j/ written y", "ʃ"])
def test_spelling_and_descriptions_are_refused(symbol):
    assert not is_ipa_symbol(symbol)


def test_packs_have_no_new_sound_problems():
    found = []
    for path in sorted(PACKS.glob("*-2026.1.json")):
        found += sound_errors(json.loads(path.read_text(encoding="utf-8")))
    assert set(found) <= KNOWN, sorted(set(found) - KNOWN)
