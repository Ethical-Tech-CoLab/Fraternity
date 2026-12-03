"""Strict IPA check for the sound fields of language packs (CONCEPT-IDEA.md §5.4A; TIMETABLE week 7).

A sound is written in slashes as IPA only. Spelling (for example "rw", "sw", "cy") is never a
sound symbol. Standard library only. This checks the form of the symbols; whether the sounds are
right is for a linguist to decide.
"""

import unicodedata

# IPA letters and marks: the IPA Extensions and Phonetic Extensions blocks, plus the modifiers
# used in the packs (ʲ ː ˈ ˌ ̃ ̪ ̥). Basic ASCII letters are IPA letters when used as sounds.
IPA_RANGES = ((0x0250, 0x02AF), (0x1D00, 0x1DBF), (0x02B0, 0x02FF), (0x0300, 0x036F), (0x0361, 0x0361))
IPA_ASCII = set("abcdefghijklmnopqrstuvwxyz")
# Two-letter symbols that are a single IPA sound (affricates, labial affricates).
IPA_DIGRAPHS = {"ts", "dz", "pf", "bv", "tʃ", "dʒ"}


def _is_ipa_char(ch):
    cp = ord(ch)
    if ch in IPA_ASCII or ch in "ʔʕɛɔɪʊəɑɒɨɯɵøœɶʌɐɘɜɞɤɣɦħɬɮɱɳɻɽɭɦɥɧʎʋʍɸʂʐʑʝʁɢʡɕʑɟɡɖɗɠɓɱʙʀʜʘǀǁǂǃŋ":
        return True
    if ch in "ːˈˌ.-":
        return True
    return any(lo <= cp <= hi for lo, hi in IPA_RANGES)


def is_ipa_symbol(symbol):
    """True if `symbol` is slash-delimited IPA with no spelling and no description in it."""
    if len(symbol) < 3 or symbol[0] != "/" or symbol[-1] != "/":
        return False
    body = symbol[1:-1]
    if not body or " " in body:
        return False
    if not all(_is_ipa_char(c) for c in unicodedata.normalize("NFD", body)):
        return False
    # An all-ASCII multi-letter body is a spelling unless it is a known IPA digraph.
    if body.isascii() and len(body) > 1 and body not in IPA_DIGRAPHS:
        return False
    return True


def sound_errors(pack):
    """Errors for the sound fields of one pack (phoneme_inventory, spelling_conventions, listener_confusions)."""
    pid = pack.get("pack_id", "?")
    errors = []
    for entry in pack.get("phoneme_inventory", []):
        if not is_ipa_symbol(entry["symbol"]):
            errors.append(f"{pid}: phoneme_inventory symbol {entry['symbol']!r} is not strict IPA")
    for conv in pack.get("spelling_conventions", []):
        if not is_ipa_symbol(conv.get("sound", "")):
            errors.append(f"{pid}: spelling_conventions sound {conv.get('sound')!r} is not strict IPA")
    for conf in pack.get("listener_confusions", []):
        for s in conf.get("sounds", []):
            if not is_ipa_symbol(s):
                errors.append(f"{pid}: listener_confusions sound {s!r} is not strict IPA")
    return errors
