"""Sound comparison (CONCEPT-IDEA.md §5.4A; TIMETABLE week 7). Standard library only.

A written name is read into a sequence of IPA sounds, using the pack's spelling conventions
(longest match first, for the writer's language when known). Two sound sequences are compared
with a weighted edit distance: equal sounds cost 0, sounds that a listener confuses (the pack's
listener_confusions groups) cost 0.3, other substitutions and insertions or deletions cost 1.

This is a first reading, one per name: the spec asks for a set of readings, each with its rule,
and that is not built yet. The result is a comparison score, never a match on its own (T17).
"""

import re

CONFUSED_COST = 0.3


def _spelling_table(pack, writer_language=None):
    table = {}
    if writer_language and not any(c.get("writer_language") == writer_language
                                   for c in pack.get("spelling_conventions", [])):
        writer_language = None  # no convention for this writer's language: use all of them
    for conv in pack.get("spelling_conventions", []):
        if writer_language and conv.get("writer_language") != writer_language:
            continue
        sound = conv.get("sound", "")
        if not re.fullmatch(r"/[^/ ]+/", sound):
            continue  # descriptions such as "(silent h)" are not sounds
        for spelling in conv.get("spellings", []):
            if " " in spelling or not spelling:
                continue  # a rule in words, not a spelling
            table.setdefault(spelling.casefold(), (sound, f"{conv.get('writer_language')}:{spelling}"))
    return table


def read_sounds(name, pack, writer_language=None):
    """Greedy longest-match reading. Returns [(sound, rule), ...]. Unmatched letters read as themselves."""
    table = _spelling_table(pack, writer_language)
    keys = sorted(table, key=len, reverse=True)
    text = name.casefold()
    out, i = [], 0
    while i < len(text):
        if text[i] == " " or not text[i].isalpha():
            i += 1
            continue
        for k in keys:
            if text.startswith(k, i):
                out.append(table[k])
                i += len(k)
                break
        else:
            out.append((f"/{text[i]}/", "letter"))
            i += 1
    return out


def _confused(a, b, pack):
    for conf in pack.get("listener_confusions", []):
        group = set(conf.get("sounds", []))
        if a in group and b in group:
            return True
    return False


def sound_distance(seq_a, seq_b, pack):
    """Weighted edit distance between two sound sequences (lists of sound symbols)."""
    n, m = len(seq_a), len(seq_b)
    prev = [float(j) for j in range(m + 1)]
    for i in range(1, n + 1):
        cur = [float(i)] + [0.0] * m
        for j in range(1, m + 1):
            a, b = seq_a[i - 1], seq_b[j - 1]
            if a == b:
                sub = 0.0
            elif _confused(a, b, pack):
                sub = CONFUSED_COST
            else:
                sub = 1.0
            cur[j] = min(prev[j] + 1.0, cur[j - 1] + 1.0, prev[j - 1] + sub)
        prev = cur
    return prev[m]


def sound_similarity(name_a, name_b, pack, writer_a=None, writer_b=None):
    """1.0 for the same sounds, falling towards 0 as they differ. Compared with the spelling elsewhere."""
    sa = [s for s, _ in read_sounds(name_a, pack, writer_a)]
    sb = [s for s, _ in read_sounds(name_b, pack, writer_b)]
    if not sa and not sb:
        return 1.0
    return 1.0 - sound_distance(sa, sb, pack) / max(len(sa), len(sb))


MAX_READINGS = 6
MAX_COLLECTED = 200  # enumerate this many before ranking, so the cap does not hide alternatives


def read_all(name, pack, writer_language=None, max_readings=MAX_READINGS):
    """A set of readings of one name (CONCEPT-IDEA §5.4A): every spelling that can match at a
    position gives its own branch, and a sound a listener confuses gives its alternative branch.
    Each reading is [(sound, rule), ...]. Duplicates are removed; at most `max_readings` are kept,
    the first ones found (longest spellings first)."""
    table = _spelling_table(pack, writer_language)
    keys = sorted(table, key=len, reverse=True)
    text = name.casefold()
    confused = {}
    for conf in pack.get("listener_confusions", []):
        group = conf.get("sounds", [])
        for s in group:
            confused.setdefault(s, set()).update(x for x in group if x != s)

    readings = []

    def walk(i, acc):
        if len(readings) >= MAX_COLLECTED:
            return
        if i >= len(text):
            if acc not in readings:
                readings.append(acc)
            return
        if text[i] == " " or not text[i].isalpha():
            walk(i + 1, acc)
            return
        matches = [k for k in keys if text.startswith(k, i)]
        if not matches:
            sound = f"/{text[i]}/"
            walk(i + 1, acc + [(sound, "letter")])
            for alt in sorted(confused.get(sound, ())):
                walk(i + 1, acc + [(alt, f"letter (heard as {alt})")])
            return
        for k in matches:
            sound, rule = table[k]
            walk(i + len(k), acc + [(sound, rule)])
            for alt in sorted(confused.get(sound, ())):
                walk(i + len(k), acc + [(alt, f"{rule} (heard as {alt})")])

    walk(0, [])
    # Fewest alternatives first: the plain spelling readings, then one confusion, and so on.
    readings.sort(key=lambda r: sum(" (heard as" in rule or "heard as" in rule for _, rule in r))
    return readings[:max_readings] or [[]]


def set_similarity(name_a, name_b, pack, writer_a=None, writer_b=None):
    """Best similarity over the pairs of readings: the names match if some reading of each agrees."""
    best = 0.0
    for ra in read_all(name_a, pack, writer_a):
        for rb in read_all(name_b, pack, writer_b):
            sa = [s for s, _ in ra]
            sb = [s for s, _ in rb]
            if not sa and not sb:
                return 1.0
            best = max(best, 1.0 - sound_distance(sa, sb, pack) / max(len(sa), len(sb), 1))
    return best
