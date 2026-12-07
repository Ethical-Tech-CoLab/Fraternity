"""Probabilistic name-and-sex score (week 8): direction of the weights and no age used."""

from namebridge.score import estimate, weight


def rec(pid, name, sex="F"):
    return {"person": pid, "name": name, "sex": sex}


TRAIN = ([rec(f"p{i}", f"Name{i} Common") for i in range(30)]
         + [rec("rare", "Zebedee Quintus"), rec("rare", "Zebedee Quintus")]
         + [rec(f"x{i}", f"Other{i} Common", "M") for i in range(30)])


def test_rare_name_agreement_is_stronger_than_common():
    p = estimate(TRAIN)
    w_rare = weight(p, {"name": "Zebedee Quintus", "sex": "F"}, {"name": "Zebedee Quintus", "sex": "F"})
    w_common = weight(p, {"name": "Name1 Common", "sex": "F"}, {"name": "Name1 Common", "sex": "F"})
    assert w_rare > w_common


def test_sex_disagreement_lowers_the_score():
    p = estimate(TRAIN)
    same = weight(p, {"name": "Zebedee Quintus", "sex": "F"}, {"name": "Zebedee Quintus", "sex": "F"})
    other = weight(p, {"name": "Zebedee Quintus", "sex": "F"}, {"name": "Zebedee Quintus", "sex": "M"})
    assert other < same


def test_no_age_or_birth_year_field_is_used():
    p = estimate(TRAIN)
    a = weight(p, {"name": "Zebedee Quintus", "sex": "F"}, {"name": "Zebedee Quintus", "sex": "F"})
    b = weight(p, {"name": "Zebedee Quintus", "sex": "F", "age_about": 20},
               {"name": "Zebedee Quintus", "sex": "F", "birth_year": 1950})
    assert a == b
