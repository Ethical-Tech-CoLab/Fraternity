"""Evaluate the alignment name score on the benchmark (week 8). Same candidate pool and queries as the baseline.

Run: python -m namebridge.benchmark.align_eval [--build build/benchmark] [--limit 1000] [--split dev|test]
"""
import json
import math
import random
import sys
from collections import defaultdict
from pathlib import Path

from namebridge.alignment import align_score, learn
from namebridge.benchmark.baseline import KS, _read, _tokens, build_index
from namebridge.score import estimate
from namebridge.similarity import fold
from namebridge.tiebreak import neutral


def evaluate(build, limit=1000, split="dev"):
    build = Path(build)
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    public_r = {r["record_id"]: r for r in _read(build / "public" / "records.jsonl")}
    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    public_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}
    rng = random.Random(20261124)
    train = [{"name": public_r[r]["name"], "sex": public_r[r].get("sex"), "person": gold_r[r]["person"]}
             for r, g in gold_r.items() if g["split"] == "train" and g["searchable"]]
    w, default = learn(train, rng)
    params = estimate([{"person": t["person"], "name": t["name"], "sex": t["sex"]} for t in train])
    ids = [r for r, g in gold_r.items() if g["split"] == split and g["searchable"]]
    cands = [(r, gold_r[r]["person"], public_r[r]["name"]) for r in ids]
    index = build_index(cands)
    sex = {r: public_r[r].get("sex") for r in ids}
    pr = defaultdict(set)
    for r in ids:
        pr[gold_r[r]["person"]].add(r)
    queries = [q for q, g in sorted(gold_q.items())
               if g.get("split") == split and g["expected"] == "found" and g["sought_person"] in pr][:limit]
    hits = {k: 0 for k in KS}
    for q in queries:
        sq = public_q[q]["sought"]
        qn, qsex = fold(sq["name"]), sq.get("sex")
        pool = set()
        for t in _tokens(sq["name"]):
            pool.update(index.get(t, ()))
        scored = []
        for i in pool:
            rid, _, name = cands[i]
            s = align_score(qn, fold(name), w, default)
            if qsex and sex[rid]:
                s += math.log2(params["m_sex"] / params["u_sex"]) if qsex == sex[rid] else math.log2((1 - params["m_sex"]) / (1 - params["u_sex"]))
            scored.append((s, rid))
        ranked = [rid for _, rid in sorted(scored, key=lambda c: (-c[0], neutral(q, c[1])))]
        truth = pr[gold_q[q]["sought_person"]]
        for k in KS:
            if truth & set(ranked[:k]):
                hits[k] += 1
    return {"queries_in_pool": len(queries),
            "recall_at": {f"@{k}": round(hits[k] / len(queries), 4) for k in KS} if queries else {},
            "uses": "alignment of name characters, weights learned from train pairs; sex; no age or birth year"}


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    print(json.dumps(evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), opt("--split", "dev")), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
