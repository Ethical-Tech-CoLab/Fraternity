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


THRESHOLDS = (0.80, 0.90, 0.95)


def false_candidates(build, split="dev", limit=1000):
    """Measures what a shown top-1 candidate would do, at each threshold (audit item 3).

    For 'found' queries: how often the top-1 is shown, and how often the shown top-1 is the right person.
    For 'not_present' queries (the person is not in the records): how often a top-1 is shown anyway.
    The baseline has no abstention, so this shows the cost of showing candidates at each threshold.
    """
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
    owner = {rid: person for rid, person, _ in dev_records}

    found = [qid for qid, g in sorted(gold_q.items())
             if g.get("split") == split and g["expected"] == "found" and g["sought_person"] in person_records][:limit]
    absent = [qid for qid, g in sorted(gold_q.items())
              if g.get("split") == split and g["expected"] == "not_present"][:limit]

    def top1(qid):
        ranked = rank(public_q[qid]["sought"]["name"], dev_records, index, k=1)
        if not ranked:
            return None, None
        rid = ranked[0]
        score = jaro_winkler(fold(public_q[qid]["sought"]["name"]), fold(next(r[2] for r in dev_records if r[0] == rid)))
        return rid, score

    out = {"found_queries": len(found), "not_present_queries": len(absent), "by_threshold": {}}
    top_found = {qid: top1(qid) for qid in found}
    top_absent = {qid: top1(qid) for qid in absent}
    for t in THRESHOLDS:
        shown_f = [qid for qid, (rid, sc) in top_found.items() if rid is not None and sc >= t]
        right = [qid for qid in shown_f if owner[top_found[qid][0]] == gold_q[qid]["sought_person"]]
        shown_a = [qid for qid, (rid, sc) in top_absent.items() if rid is not None and sc >= t]
        out["by_threshold"][f"{t:.2f}"] = {
            "found_top1_shown": round(len(shown_f) / len(found), 4) if found else None,
            "precision_of_shown_found": round(len(right) / len(shown_f), 4) if shown_f else None,
            "not_present_top1_shown": round(len(shown_a) / len(absent), 4) if absent else None,
        }
    out["uses"] = "dev split only; folded names; Jaro-Winkler top-1; no abstention in the baseline"
    return out


def family_bootstrap(build, split="dev", limit=1000, reps=2000, seed=20261124):
    """95% percentile intervals by resampling FAMILIES (BENCHMARK_PROTOCOL §5), not queries (audit item 2)."""
    import random
    build = Path(build)
    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    public_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}
    public_r = _read(build / "public" / "records.jsonl")
    people = {p["id"]: p for p in _read(build / "people.jsonl")}
    dev_records = [(r["record_id"], gold_r[r["record_id"]]["person"], r["name"]) for r in public_r
                   if gold_r[r["record_id"]]["split"] == split and gold_r[r["record_id"]]["searchable"]]
    person_records = defaultdict(set)
    for rid, person, _ in dev_records:
        person_records[person].add(rid)
    index = build_index(dev_records)
    queries = [qid for qid, g in sorted(gold_q.items())
               if g.get("split") == split and g["expected"] == "found" and g["sought_person"] in person_records][:limit]
    per_query = []  # (family, hit@1, hit@10, hit@20)
    for qid in queries:
        sought = gold_q[qid]["sought_person"]
        top = rank(public_q[qid]["sought"]["name"], dev_records, index, k=max(KS))
        fam = people[sought]["family"]
        per_query.append((fam, *[bool(person_records[sought] & set(top[:k])) for k in KS]))
    families = sorted({f for f, *_ in per_query})
    by_family = defaultdict(list)
    for row in per_query:
        by_family[row[0]].append(row[1:])
    rng = random.Random(seed)
    boots = {k: [] for k in KS}
    for _ in range(reps):
        sample = [rng.choice(families) for _ in families]
        rows = [r for f in sample for r in by_family[f]]
        n = len(rows)
        for j, k in enumerate(KS):
            boots[k].append(sum(r[j] for r in rows) / n)
    out = {"queries": len(per_query), "families": len(families), "reps": reps, "recall_at": {}}
    for j, k in enumerate(KS):
        vals = sorted(boots[k]); lo, hi = vals[int(0.025 * reps)], vals[int(0.975 * reps) - 1]
        point = sum(r[j] for _, *r in per_query) / len(per_query)
        out["recall_at"][f"@{k}"] = {"point": round(point, 4), "ci95_family_bootstrap": [round(lo, 4), round(hi, 4)]}
    out["uses"] = "dev split; name-only Jaro-Winkler; percentile bootstrap over families"
    return out


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    if "--family-bootstrap" in argv:
        result = family_bootstrap(opt("--build", "build/benchmark"), opt("--split", "dev"), int(opt("--limit", 1000)))
    elif "--false-candidates" in argv:
        result = false_candidates(opt("--build", "build/benchmark"), opt("--split", "dev"), int(opt("--limit", 1000)))
    else:
        result = evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), opt("--split", "dev"))
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
