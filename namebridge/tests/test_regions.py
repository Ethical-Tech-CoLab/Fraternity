"""Province distances from official administrative centres."""
from namebridge.regions import haversine_km, load_centres, province_distance_km


def test_known_distances_are_plausible():
    c = load_centres()
    bujumbura = c[("BI", "bujumbura")]
    gitega = c[("BI", "gitega")]
    d = haversine_km(bujumbura, gitega)
    assert 40 < d < 90  # two neighbouring provinces of Burundi
    assert province_distance_km("CD", "Nord-Kivu", "Kinshasa") > 1500  # east and west of the DR Congo


def test_unknown_province_gives_none_not_a_guess():
    assert province_distance_km("BI", "Bujumbura", "Nowhere") is None
