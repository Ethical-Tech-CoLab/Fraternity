"""Province distances from official administrative centres and polygon centroids."""
from namebridge.regions import haversine_km, load_centres, province_distance_km


def test_known_distances_are_plausible():
    c = load_centres()
    d = haversine_km(c[("BI", "bujumbura", "current")], c[("BI", "gitega", "current")])
    assert 40 < d < 90  # two neighbouring current provinces of Burundi
    assert province_distance_km("CD", "Nord-Kivu", "Kinshasa") > 1500  # east and west of the DR Congo
    assert province_distance_km("RW", "Eastern Province", "Western Province") > 100


def test_old_burundi_provinces_use_their_own_period():
    c = load_centres()
    # Gitega exists before and after 2025: the two entries must be different records
    assert c[("BI", "gitega", "pre2025")] is not c[("BI", "gitega", "current")]
    assert province_distance_km("BI", "Ruyigi", "Cankuzo", period="pre2025") < 150


def test_periods_are_not_mixed():
    assert province_distance_km("BI", "Ruyigi", "Buhumuza", period="current") is None  # Buhumuza is only current


def test_unknown_province_gives_none_not_a_guess():
    assert province_distance_km("BI", "Bujumbura", "Nowhere") is None
