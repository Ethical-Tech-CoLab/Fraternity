"""Spelling-tolerant blocking and token-first ranking (week 8; investigator's principle, 7 Dec 2026).

Blocking: a record is a candidate when a token is within 2 letter changes of a query token
(namebridge.fuzzy). Ranking: an exact token match counts 1, a token within 2 letter changes counts
0.6 (a weight chosen before the first run, not tuned), ties broken by Jaro-Winkler. Dev split,
same 1,000 queries as the other evaluations; a miss counts as a miss. No age or birth year.

Run: python -m namebridge.benchmark.spelling_eval [--build build/benchmark] [--limit 1000]
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

from namebridge.benchmark.baseline import KS, _read, _tokens
from namebridge.fuzzy import FuzzyIndex, edit_distance
from namebridge.similarity import fold, jaro_winkler

NEAR_WEIGHT = 0.6
MAX_EDITS = 2


def evaluate(build, limit=1000, max_edits=MAX_EDITS):
    build = Path(build)
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    pub_r = {r["record_id"]: r for r in _read(build / "public" / "records.jsonl")}
    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    pub_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}
    dev = [(rid, gold_r[rid]["person"], pub_r[rid]["name"]) for rid in pub_r
           if gold_r[rid]["split"] == "dev" and gold_r[rid]["searchable"]]
    person = defaultdict(set)
    for rid, p, _ in dev:
        person[p].add(rid)
    index = FuzzyIndex({i: _tokens(n) for i, (_, _, n) in enumerate(dev)}, max_edits=max_edits)
    queries = [q for q, g in sorted(gold_q.items())
               if g.get("split") == "dev" and g["expected"] == "found" and g["sought_person"] in person][:limit]

    def score(qt, qf, name):  # noqa: E306
        rt = _tokens(name)
        s = 0.0
        for t in qt:
            if t in rt:
                s += 1.0
            elif min((edit_distance(t, x) for x in rt), default=99) <= max_edits:
                s += NEAR_WEIGHT
        return (s / max(1, len(qt)), jaro_winkler(qf, fold(name)))

    hits = {k: 0 for k in KS}
    for qid in queries:
        name = pub_q[qid]["sought"]["name"]
        qt = _tokens(name)
        truth = person[gold_q[qid]["sought_person"]]
        pool = [dev[i] for i in index.lookup(qt)]
        ranked = sorted(pool, key=lambda c: score(qt, fold(name), c[2]), reverse=True)
        top = [c[0] for c in ranked[:max(KS)]]
        for k in KS:
            if truth & set(top[:k]):
                hits[k] += 1
    n = len(queries)
    return {"max_edits": max_edits, "queries": n, "recall_at": {f"@{k}": round(hits[k] / n, 4) for k in KS},
            "uses": "spelling-tolerant blocking (2 letters) and token-first ranking; no age or birth year"}


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    print(json.dumps(evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), int(opt("--edits", MAX_EDITS))), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
