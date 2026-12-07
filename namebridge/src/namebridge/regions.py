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


def province_distance_km(country, prov_a, prov_b, period="current", centres=None):
    """Kilometres between two provinces of one country in one period, or None if either is unknown.
    Never mixes periods: a pre-2025 province is not compared with a current one here."""
    centres = centres or load_centres()
    a = centres.get((country, prov_a.casefold(), period))
    b = centres.get((country, prov_b.casefold(), period))
    if a is None or b is None:
        return None
    return haversine_km(a, b)
