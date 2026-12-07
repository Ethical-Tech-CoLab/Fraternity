"""Sound comparison on the benchmark (week 7 -> 8; CONCEPT-IDEA §5.4A; BENCHMARK_PROTOCOL §5).

Re-ranks the same candidate pool as the name-only baseline (token blocking), so the ceiling is the
share of queries whose true person is in that pool at all. For each dev query with a findable
answer, reports recall@K for: Jaro-Winkler on spelling, sound similarity, and their average.
Sliced by how the sought person's records were written (by ear or self/document). Dev split only.
No age or birth year is used (G10 does not apply).

Run: python -m namebridge.benchmark.sound_eval [--build build/benchmark] [--limit 1000]
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

from namebridge.benchmark.baseline import KS, _read, _tokens, build_index
from namebridge.similarity import fold, jaro_winkler
from namebridge.sound import set_similarity, sound_similarity

PACK_BY_ORIGIN = {"RW": "rw-kiny-2026.1", "BI": "bi-kirundi-2026.1", "CD": "cd-swc-ln-2026.1"}
PACKS = Path(__file__).resolve().parents[3] / "data" / "packs"


def _pack(pack_id):
    return json.loads((PACKS / f"{pack_id}.json").read_text(encoding="utf-8"))


def evaluate(build, limit=1000, method="single"):
    build = Path(build)
    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    people = {p["id"]: p for p in _read(build / "gold" / "people.jsonl")}
    public_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}
    public_r = {r["record_id"]: r for r in _read(build / "public" / "records.jsonl")}

    dev = [rid for rid, g in gold_r.items() if g["split"] == "dev" and g["searchable"]]
    rows = [(rid, gold_r[rid]["person"], public_r[rid]) for rid in dev]
    cands = [(rid, person, r["name"]) for rid, person, r in rows]
    person_records = defaultdict(set)
    written = defaultdict(set)
    for rid, person, r in rows:
        person_records[person].add(rid)
        written[person].add(r["written_by"])
    index = build_index(cands)
    packs = {k: _pack(v) for k, v in PACK_BY_ORIGIN.items()}

    queries = [qid for qid, g in sorted(gold_q.items())
               if g.get("split") == "dev" and g["expected"] == "found" and g["sought_person"] in person_records]
    queries = queries[:limit]
    tally = defaultdict(lambda: {k: {"jw": 0, "sound": 0, "avg": 0} for k in KS})
    count = defaultdict(int)
    ceiling = 0
    for qid in queries:
        q = public_q[qid]
        sought = gold_q[qid]["sought_person"]
        origin = people[sought]["origin"]
        pack = packs[origin] if origin in packs else None
        if pack is None:
            continue
        writer = q.get("writer_language")
        pool = set()
        for tok in _tokens(q["sought"]["name"]):
            pool.update(index.get(tok, ()))
        scored = []
        for i in pool:
            rid, person, name = cands[i]
            rec_writer = public_r[rid]["writer_language"]
            jw = jaro_winkler(fold(q["sought"]["name"]), fold(name))
            score = set_similarity if method == "set" else sound_similarity
            snd = score(q["sought"]["name"], name, pack, writer_a=writer, writer_b=rec_writer)
            scored.append((jw, snd, (jw + snd) / 2, rid, person))
        truth = person_records[sought]
        ceiling += 1  # every query in the fixed list counts; a miss is a miss
        slice_key = "by_ear" if "ear" in written[sought] else "self_or_document"
        count[slice_key] += 1
        for name_idx, key in ((0, "jw"), (1, "sound"), (2, "avg")):
            ranked = sorted(scored, key=lambda s: -s[name_idx])
            top = [s[3] for s in ranked[:max(KS)]]
            for k in KS:
                if truth & set(top[:k]):
                    tally[slice_key][k][key] += 1
                    tally["all"][k][key] += 1
        count["all"] += 1
    out = {"queries_evaluated": count["all"], "queries_in_pool": ceiling,
           "by_slice": {}}
    for slice_name in ("all", "by_ear", "self_or_document"):
        n = count[slice_name]
        if not n:
            continue
        out["by_slice"][slice_name] = {
            "n": n,
            **{f"recall@{k}": {m: round(tally[slice_name][k][m] / n, 4) for m in ("jw", "sound", "avg")} for k in KS},
        }
    return out


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    print(json.dumps(evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), opt("--method", "single")),
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
