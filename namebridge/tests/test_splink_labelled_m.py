"""The labelled-m variant of the Splink evaluation: its m values are a proper distribution."""

import json

from namebridge.benchmark.splink_eval import _labelled_name_m


def test_labelled_m_sums_to_one_and_follows_levels():
    rows = [
        {"unique_id": "a1", "name": "ana maria", "person": "p1"},
        {"unique_id": "a2", "name": "ana maria", "person": "p1"},
        {"unique_id": "a3", "name": "ana mariya", "person": "p1"},
        {"unique_id": "b1", "name": "bo", "person": "p2"},
        {"unique_id": "b2", "name": "bo", "person": "p2"},
    ]
    names = ["Exact match", ">=0.95", ">=0.9", ">=0.8", ">=0.7", ">=0.6", "ELSE"]
    levels = [{"is_null_level": True, "sql_condition": '"name_l" IS NULL OR "name_r" IS NULL'}]
    levels += [{"is_null_level": False, "sql_condition": n} for n in names]
    settings = {"comparisons": [{"output_column_name": "name", "comparison_levels": levels}]}
    out, table, n = _labelled_name_m(json.loads(json.dumps(settings)), rows)
    assert set(table) == set(names)
    assert abs(sum(table.values()) - 1.0) < 1e-9
    assert table["Exact match"] > table["ELSE"]  # identical names are the common match case
    assert n == 4  # same-person pairs: p1 gives 3 pairs, p2 gives 1
