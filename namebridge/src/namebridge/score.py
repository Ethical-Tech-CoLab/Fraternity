"""Probabilistic name-and-sex score, standard library only (CONCEPT-IDEA §5.6; week 8).

A Fellegi-Sunter style weight: for each field, how much an agreement or a disagreement is
evidence that two records are the same person. m = how often the field agrees for the same
person; u = how often it agrees by chance. For names, u depends on how common the name is
(term frequency): an agreement on a rare name is stronger evidence than on a common one.

Parameters are estimated only from the TRAINING split (never dev or test). Age and birth year
are not used (G10 does not apply to this score). Synthetic data only.
"""

import math
import random
from collections import Counter

from namebridge.similarity import fold, jaro_winkler

NAME_AGREE = 0.9  # Jaro-Winkler on folded names at or above this counts as agreement


def estimate(train_records, seed=1, pairs=20000):
    """train_records: list of dicts with 'person', 'name' (raw), 'sex' (or None).
    Returns the parameters: m_name, u_name_avg, m_sex, u_sex, name_counts, n."""
    rng = random.Random(seed)
    by_person = {}
    for r in train_records:
        by_person.setdefault(r["person"], []).append(r)
    same = []
    for recs in by_person.values():
        for a, b in zip(recs, recs[1:]):
            same.append((a, b))
    rng.shuffle(same)
    same = same[:pairs]
    records = list(train_records)
    rand = [(rng.choice(records), rng.choice(records)) for _ in range(pairs)]
    rand = [(a, b) for a, b in rand if a["person"] != b["person"]]

    def name_agree(a, b):
        return jaro_winkler(fold(a["name"]), fold(b["name"])) >= NAME_AGREE

    m_name = (sum(name_agree(a, b) for a, b in same) + 1) / (len(same) + 2)
    u_name = (sum(name_agree(a, b) for a, b in rand) + 1) / (len(rand) + 2)

    def sex_pairs(seq):
        return [(a["sex"], b["sex"]) for a, b in seq if a["sex"] and b["sex"]]

    s_same, s_rand = sex_pairs(same), sex_pairs(rand)
    m_sex = (sum(x == y for x, y in s_same) + 1) / (len(s_same) + 2)
    u_sex = (sum(x == y for x, y in s_rand) + 1) / (len(s_rand) + 2)
    counts = Counter(fold(r["name"]) for r in records)
    return {"m_name": m_name, "u_name_avg": u_name, "m_sex": m_sex, "u_sex": u_sex,
            "name_counts": counts, "n": len(records)}


def _tf(params, name):
    """Chance of this exact folded name in a random record (term frequency), at least one record."""
    return max(params["name_counts"].get(fold(name), 0), 1) / params["n"]


SOUND_AGREE = 0.9  # sound similarity (sound.py) at or above this counts as agreement


def estimate_sound(params, train_records, packs, seed=1, pairs=20000):
    """Adds m_sound and u_sound, estimated like the name, using the record's own language pack."""
    from namebridge.sound import sound_similarity
    rng = random.Random(seed)
    by_person = {}
    for r in train_records:
        by_person.setdefault(r["person"], []).append(r)
    same = [(a, b) for recs in by_person.values() for a, b in zip(recs, recs[1:])]
    rng.shuffle(same)
    same = same[:pairs]
    rand = [(rng.choice(train_records), rng.choice(train_records)) for _ in range(pairs)]
    rand = [(a, b) for a, b in rand if a["person"] != b["person"]]

    def agree(a, b):
        pack = packs.get(a.get("claimed_origin"))
        if pack is None:
            return None
        return sound_similarity(a["name"], b["name"], pack) >= SOUND_AGREE

    s = [x for x in (agree(a, b) for a, b in same) if x is not None]
    u = [x for x in (agree(a, b) for a, b in rand) if x is not None]
    params["m_sound"] = (sum(s) + 1) / (len(s) + 2)
    params["u_sound"] = (sum(u) + 1) / (len(u) + 2)
    params["packs"] = packs
    return params


def weight(params, query, record, use_sound=False):
    """Log-likelihood weight in bits: higher means more evidence that the two are the same person."""
    w = 0.0
    sim = jaro_winkler(fold(query["name"]), fold(record["name"]))
    m = params["m_name"]
    if sim >= NAME_AGREE:
        # Agreement on a common name is weak evidence; on a rare name, strong.
        u = min(max(_tf(params, query["name"]), params["u_name_avg"] * 0.01), 0.999)
        w += math.log2(m / u)
    else:
        w += math.log2((1 - m) / (1 - params["u_name_avg"]))
    if query.get("sex") and record.get("sex"):
        if query["sex"] == record["sex"]:
            w += math.log2(params["m_sex"] / params["u_sex"])
        else:
            w += math.log2((1 - params["m_sex"]) / (1 - params["u_sex"]))
    if use_sound and "m_sound" in params:
        from namebridge.sound import sound_similarity
        pack = params["packs"].get(record.get("claimed_origin"))
        if pack is not None:
            agree = sound_similarity(query["name"], record["name"], pack, writer_b=record.get("writer_language")) >= SOUND_AGREE
            ms, us = params["m_sound"], params["u_sound"]
            w += math.log2(ms / us) if agree else math.log2((1 - ms) / (1 - us))
    return w
