"""Distance between two provinces, from official administrative centres (week 5-9 structure; decision on the look-alike rule is deferred).

Only the distance is computed here. Whether a distance counts as evidence that two people differ is a
separate rule, with a threshold that is a parameter, not a default. Standard library only.
"""
import json
import math
from pathlib import Path

CENTRES = Path(__file__).resolve().parents[2] / "data" / "places" / "province_centres.json"
EARTH_KM = 6371.0


def load_centres(path=CENTRES):
    """Keyed by (country, province name, period). Period is "current" or "pre2025"; the same name can
    exist in both (Gitega, Bujumbura), so period is part of the key."""
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {(u["country"], u["province"].casefold(), u["period"]): u for u in data["units"]}


def haversine_km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a["lat"], a["lon"], b["lat"], b["lon"]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * EARTH_KM * math.asin(math.sqrt(h))


# Confidence levels, kept as separate states (never merged into a single "yes"):
#   low      default for every province distance: the centre basis is official or geometric, but the
#            distance has not been checked against any record or second source
#   raised   a documented piece of evidence has been added (see UPGRADES); the level is then set by the
#            person who reviewed the evidence, never by this code
LOW = "low"
RAISED = "raised"
UPGRADES = ("second official source for the same centre", "checked against records of the same family or place",
            "reviewer decision recorded in data/reviews/ with the evidence")


def province_distance(country, prov_a, prov_b, period="current", centres=None, evidence=None):
    """Distance between two provinces of one country and period, with its confidence.

    Returns None when either province is unknown (never a guess). The confidence is "low" unless
    `evidence` names a reviewed upgrade in UPGRADES. Periods are never mixed.
    """
    centres = centres or load_centres()
    a = centres.get((country, prov_a.casefold(), period))
    b = centres.get((country, prov_b.casefold(), period))
    if a is None or b is None:
        return None
    level = LOW
    if evidence and all(e in UPGRADES for e in evidence):
        level = RAISED
    return {"km": round(haversine_km(a, b), 1), "confidence": level,
            "basis": sorted({a["basis"], b["basis"]}),
            "sources": sorted({a["source_name"], b["source_name"]}),
            "evidence": list(evidence or [])}


def province_distance_km(country, prov_a, prov_b, period="current", centres=None):
    """Kilometres only, for callers that need a number. Carries no confidence: use province_distance."""
    d = province_distance(country, prov_a, prov_b, period, centres)
    return None if d is None else d["km"]
