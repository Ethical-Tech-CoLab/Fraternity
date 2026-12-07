"""Splink model for name, sex and (optionally) province, evaluated on the benchmark (week 8).

Approved by the professor (as reported by the user, 7 Dec 2026). Splink runs locally on DuckDB: no
data leaves the machine. Parameters (m and u) are trained on the TRAIN split only; evaluation is on
the dev split, against the same queries as the baseline. No age or birth year is used (G10 open).
Province is a low-confidence field: it is included only in the run that says so, and its weight
is reported separately.

Run: python -m namebridge.benchmark.splink_eval [--build build/benchmark] [--limit 1000] [--no-province]
"""

import json
import sys
import tempfile
from collections import defaultdict
from pathlib import Path

import pandas as pd
from metaphone import doublemetaphone
from splink import DuckDBAPI, Linker, SettingsCreator, block_on
from splink.blocking_rule_library import CustomRule
from splink import comparison_library as cl

from namebridge.benchmark.baseline import KS, _read
from namebridge.similarity import fold
from namebridge.tiebreak import neutral


_DEBUG = False


def _first_token(name):
    toks = fold(name).replace("-", " ").split()
    return toks[0] if toks else ""


def _dm(name):
    tok = _first_token(name)
    return (doublemetaphone(tok)[0] or "") if tok else ""


def _frame(rows):
    df = pd.DataFrame(rows)
    df["first_token"] = df["name"].map(_first_token)
    df["dm_first"] = df["name"].map(_dm)
    # every token, so a name written in another order still shares a token with the record (as in the baseline)
    df["tokens"] = df["name"].map(lambda n: sorted(set(fold(n).replace("-", " ").split())))
    return df


def _settings(link_type, use_province):
    # five name-similarity levels: chosen on dev (7 Dec), confirmed once on the held-out test split (7 Dec)
    comps = [cl.JaroWinklerAtThresholds("name", [0.95, 0.9, 0.8, 0.7, 0.6]), cl.ExactMatch("sex").configure(term_frequency_adjustments=False)]
    if use_province:
        comps.append(cl.ExactMatch("province").configure(term_frequency_adjustments=False))
    return SettingsCreator(link_type=link_type, comparisons=comps,
                           blocking_rules_to_generate_predictions=[CustomRule("list_has_any(l.tokens, r.tokens)"), block_on("dm_first")],
                           retain_intermediate_calculation_columns=False)


def evaluate(build, limit=1000, use_province=True, split="dev"):
    build = Path(build)
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    public_r = {r["record_id"]: r for r in _read(build / "public" / "records.jsonl")}
    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    public_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}

    def rec_row(rid):
        p = public_r[rid]
        return {"unique_id": rid, "name": p["name"], "sex": p.get("sex") or None,
                "province": p.get("province_of_origin") or None, "person": gold_r[rid]["person"]}

    train_rows = [rec_row(rid) for rid, g in gold_r.items() if g["split"] == "train" and g["searchable"]]
    dev_ids = [rid for rid, g in gold_r.items() if g["split"] == split and g["searchable"]]
    dev_rows = [rec_row(rid) for rid in dev_ids]
    person_records = defaultdict(set)
    for r in dev_rows:
        person_records[r["person"]].add(r["unique_id"])

    train_df = _frame(train_rows)
    train_df["source_dataset"] = "train"
    db = DuckDBAPI()
    trainer = Linker(train_df, _settings("dedupe_only", use_province), db)
    trainer.training.estimate_u_using_random_sampling(max_pairs=2e5, seed=20261124)
    trainer.training.estimate_parameters_using_expectation_maximisation(block_on("first_token"))
    trainer.training.estimate_parameters_using_expectation_maximisation(block_on("dm_first"))

    queries = [qid for qid, g in sorted(gold_q.items())
               if g.get("split") == split and g["expected"] == "found" and g["sought_person"] in person_records]
    queries = queries[:limit]
    q_rows = []
    for qid in queries:
        s = public_q[qid]["sought"]
        q_rows.append({"unique_id": qid, "name": s["name"], "sex": s.get("sex") or None,
                       "province": s.get("province_of_origin") or None})
    q_df, dev_df = _frame(q_rows), _frame(dev_rows)
    dev_df = dev_df.drop(columns=["person"])  # the answer is kept outside the linker
    q_df["source_dataset"] = "queries"
    dev_df["source_dataset"] = "records"

    with tempfile.TemporaryDirectory() as tmp:
        model = Path(tmp) / "model.json"
        trainer.misc.save_model_to_json(str(model), overwrite=True)
        settings = json.loads(model.read_text(encoding="utf-8"))
    settings["link_type"] = "link_only"
    if _DEBUG:
        fresh = Linker([q_df, dev_df], _settings("link_only", use_province), DuckDBAPI())
        print("fresh rows", len(fresh.inference.predict().as_pandas_dataframe()), "q", len(q_df), "dev", len(dev_df), file=sys.stderr)
    linker = Linker([q_df, dev_df], settings, DuckDBAPI())  # a fresh database: the trainer's tables must not be reused
    pred = linker.inference.predict().as_pandas_dataframe()
    if _DEBUG:
        print("pred rows", len(pred), pred[["unique_id_l","unique_id_r","match_weight"]].head(3).to_string(), file=sys.stderr)

    sought = {q: gold_q[q]["sought_person"] for q in queries}
    by_query = defaultdict(list)
    for row in pred.itertuples(index=False):
        by_query[row.unique_id_l].append((row.match_weight, row.unique_id_r))
    hits = {k: 0 for k in KS}
    used = 0
    for qid in queries:
        truth = person_records[sought[qid]]
        cands = by_query.get(qid, [])
        used += 1  # every query in the fixed list counts
        # ties broken by record id: the order of rows returned by DuckDB is not fixed between runs
        ranked = [rid for _, rid in sorted(cands, key=lambda c: (-c[0], neutral(qid, c[1])))]
        for k in KS:
            if truth & set(ranked[:k]):
                hits[k] += 1
    return {"queries_in_pool": used,
            "recall_at": {f"@{k}": round(hits[k] / used, 4) for k in KS} if used else {},
            "province_used": use_province,
            "uses": "name, sex" + (" and province (low confidence)" if use_province else "") + "; no age; m and u from the train split"}


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    result = evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), "--no-province" not in argv, opt("--split", "dev"))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
