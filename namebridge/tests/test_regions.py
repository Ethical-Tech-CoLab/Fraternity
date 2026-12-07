"""Province distances, with confidence kept as low unless reviewed evidence is recorded."""
import pytest

from namebridge.regions import LOW, RAISED, haversine_km, load_centres, province_distance, province_distance_km


def test_known_distances_are_plausible():
    c = load_centres()
    d = haversine_km(c[("BI", "bujumbura", "current")], c[("BI", "gitega", "current")])
    assert 40 < d < 90
    assert province_distance_km("CD", "Nord-Kivu", "Kinshasa") > 1500


def test_every_distance_is_low_confidence_by_default():
    d = province_distance("RW", "Eastern Province", "Western Province")
    assert d["confidence"] == LOW
    assert d["evidence"] == []


def test_evidence_raises_the_level_only_when_it_is_a_listed_upgrade():
    d = province_distance("RW", "Eastern Province", "Western Province", evidence=["made up by a reviewer"])
    assert d["confidence"] == LOW  # unlisted evidence does not raise the level
    d = province_distance("RW", "Eastern Province", "Western Province",
                          evidence=["second official source for the same centre"])
    assert d["confidence"] == RAISED


def test_old_and_current_provinces_do_not_mix():
    c = load_centres()
    assert c[("BI", "gitega", "pre2025")] is not c[("BI", "gitega", "current")]
    assert province_distance("BI", "Ruyigi", "Buhumuza", period="current") is None


def test_unknown_province_gives_none_not_a_guess():
    assert province_distance("BI", "Bujumbura", "Nowhere") is None
