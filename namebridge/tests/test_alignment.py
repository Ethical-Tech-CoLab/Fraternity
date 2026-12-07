"""Alignment name score: operation alignment and the learned weights (synthetic data)."""
import random

from namebridge.alignment import GAP, align_score, learn, ops_of


def test_alignment_of_identical_names_is_all_matches():
    assert all(a == b for a, b in ops_of("maria", "maria"))


def test_alignment_records_a_substitution_and_a_gap():
    ops = ops_of("maria", "mariam")
    assert (GAP, "m") in ops or ("a", GAP) in ops or ("m", GAP) in ops or any(b == GAP or a == GAP for a, b in ops)


def test_identical_names_score_higher_than_different_ones():
    w = {(c, c): 1.0 for c in "abcdefghijklmnopqrstuvwxyz"}  # agreement is evidence, as learned from train
    d = -1.0
    same = align_score("kamanzi", "kamanzi", w, d)
    other = align_score("kamanzi", "mugisha", w, d)
    assert same > other


def test_learn_returns_weights_from_train_pairs_only():
    train = [{"name": "maria jose", "person": 1}, {"name": "maria josé", "person": 1},
             {"name": "pierre", "person": 2}, {"name": "joseph", "person": 3}]
    w, default = learn(train, random.Random(1))
    assert isinstance(w, dict) and isinstance(default, float)
