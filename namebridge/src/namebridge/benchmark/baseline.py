"""Name-only baseline v0 (week 7; CONCEPT-IDEA.md §5.4, §9.2). Not the CPIMS+ baseline.

Retrieval only: for each dev-split query whose sought person is in the benchmark, rank the
dev-split records by Jaro-Winkler similarity of the folded names, after blocking on shared name
tokens, and measure recall@K. No birth year or age is used, so this result does not depend on
the open age rule (G10). Standard library only.

Run: python -m namebridge.benchmark.baseline [--build build/benchmark] [--limit 1000]
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

from namebridge.similarity import fold, jaro_winkler

KS = (1, 5, 10, 20)
MIN_TOKEN = 3  # blocking ignores tokens shorter than this


def _read(path):
    return [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]


def _tokens(name):
    return {t for t in fold(name).replace("-", " ").split() if len(t) >= MIN_TOKEN}


def build_index(records):
    """records: list of (record_id, person, folded name). Token -> list of indices."""
    index = defaultdict(list)
    for i, (_, _, name) in enumerate(records):
        for tok in _tokens(name):
            index[tok].append(i)
    return index


from namebridge.tiebreak import neutral


def rank(query_name, records, index, k=20):
    """Top-k record ids by Jaro-Winkler, among records sharing a token with the query."""
    q = fold(query_name)
    candidates = set()
    for tok in _tokens(query_name):
        candidates.update(index.get(tok, ()))
    scored = sorted(((jaro_winkler(q, fold(records[i][2])), neutral(query_name, records[i][0])), records[i][0]) for i in candidates)
    scored.sort(key=lambda s: (-s[0][0], s[0][1]))
    return [rid for _, rid in scored[:k]]


def evaluate(build, limit=1000, split="dev"):
    build = Path(build)
    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    public_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}
    public_r = _read(build / "public" / "records.jsonl")

    dev_records = [(r["record_id"], gold_r[r["record_id"]]["person"], r["name"]) for r in public_r
                   if gold_r[r["record_id"]]["split"] == split and gold_r[r["record_id"]]["searchable"]]
    person_records = defaultdict(set)
    for rid, person, _ in dev_records:
        person_records[person].add(rid)
    index = build_index(dev_records)

    queries = [qid for qid, g in sorted(gold_q.items())
               if g.get("split") == split and g["expected"] == "found" and g["sought_person"] in person_records]
    queries = queries[:limit]
    hits = {k: 0 for k in KS}
    for qid in queries:
        sought = gold_q[qid]["sought_person"]
        top = rank(public_q[qid]["sought"]["name"], dev_records, index, k=max(KS))
        for k in KS:
            if person_records[sought] & set(top[:k]):
                hits[k] += 1
    n = len(queries)
    return {"queries": n, "records_pool": len(dev_records),
            "recall_at": {f"@{k}": round(hits[k] / n, 4) if n else None for k in KS},
            "uses": "folded names only; no age or birth year (G10 does not affect this baseline)"}


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    result = evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), opt("--split", "dev"))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
