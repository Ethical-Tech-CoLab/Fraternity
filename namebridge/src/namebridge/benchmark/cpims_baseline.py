"""CPIMS+-style baseline with Double Metaphone (week 7-8; approved by the professor, 7 Dec 2026).

Blocking and scoring follow the method in the Primero/CPIMS+ documentation (RESEARCH_LOG 26 Oct):
each name is split into tokens; a token pair matches when the Double Metaphone codes agree; the
record score is the share of the query's tokens that match, boosted when the match is exact;
candidates are ranked by that score. Not a copy of Primero's code: a reimplementation of the rule.

Dependency: the `metaphone` package (BSD), for doublemetaphone(). Dev split only; no age.
Run: python -m namebridge.benchmark.cpims_baseline [--build build/benchmark] [--limit 1000]
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

from metaphone import doublemetaphone

from namebridge.benchmark.baseline import KS, _read, _tokens
from namebridge.similarity import fold
from namebridge.tiebreak import neutral

EXACT_BOOST = 1.5


def codes(token):
    primary, secondary = doublemetaphone(fold(token))
    return {c for c in (primary, secondary) if c}


def name_codes(name):
    out = {}
    for tok in _tokens(name):
        out[tok] = codes(tok)
    return out


def score(query_codes, record_codes):
    """Share of the query's tokens that match a record token by Double Metaphone code (exact match
    weighted higher). 0 when nothing matches."""
    if not query_codes:
        return 0.0
    total = 0.0
    for qt, qc in query_codes.items():
        best = 0.0
        for rt, rc in record_codes.items():
            if qt == rt:
                best = max(best, EXACT_BOOST)
            elif qc & rc:
                best = max(best, 1.0)
        total += best
    return total / (EXACT_BOOST * len(query_codes))


def evaluate(build, limit=1000, split="dev"):
    build = Path(build)
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    public_r = {r["record_id"]: r for r in _read(build / "public" / "records.jsonl")}
    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    public_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}
    dev = [rid for rid, g in gold_r.items() if g["split"] == split and g["searchable"]]
    person_records = defaultdict(set)
    for rid in dev:
        person_records[gold_r[rid]["person"]].add(rid)
    rec_codes = {rid: name_codes(public_r[rid]["name"]) for rid in dev}
    # blocking: a record is a candidate when any token shares a Double Metaphone code with the query
    by_code = defaultdict(set)
    for rid, tc in rec_codes.items():
        for toks in tc.values():
            for c in toks:
                by_code[c].add(rid)
    queries = [qid for qid, g in sorted(gold_q.items())
               if g.get("split") == split and g["expected"] == "found" and g["sought_person"] in person_records]
    queries = queries[:limit]
    hits = {k: 0 for k in KS}
    used = 0
    for qid in queries:
        sought = gold_q[qid]["sought_person"]
        qc = name_codes(public_q[qid]["sought"]["name"])
        pool = set()
        for toks in qc.values():
            for c in toks:
                pool |= by_code.get(c, set())
        used += 1  # every query in the fixed list counts
        ranked = sorted(pool, key=lambda rid: (-score(qc, rec_codes[rid]), neutral(qid, rid)))
        for k in KS:
            if person_records[sought] & set(ranked[:k]):
                hits[k] += 1
    return {"queries_in_pool": used,
            "recall_at": {f"@{k}": round(hits[k] / used, 4) for k in KS} if used else {},
            "uses": "Double Metaphone codes of name tokens; no age, no birth year"}


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    print(json.dumps(evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), opt("--split", "dev")), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
