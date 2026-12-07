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
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {(u["country"], u["province"].casefold()): u for u in data["units"]}


def haversine_km(a, b):
    la1, lo1, la2, lo2 = map(math.radians, (a["lat"], a["lon"], b["lat"], b["lon"]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * EARTH_KM * math.asin(math.sqrt(h))


def province_distance_km(country, prov_a, prov_b, centres=None):
    """Kilometres between two current provinces of one country, or None if either is unknown."""
    centres = centres or load_centres()
    a = centres.get((country, prov_a.casefold()))
    b = centres.get((country, prov_b.casefold()))
    if a is None or b is None:
        return None
    return haversine_km(a, b)
