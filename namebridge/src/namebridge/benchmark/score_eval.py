"""Evaluate the name-and-sex score on the benchmark (week 8). Dev split; parameters from train only.

Same candidate pool and same queries as the name-only baseline (benchmark/baseline.py), so the
numbers are comparable. Reports recall@K for Jaro-Winkler alone and for the probabilistic score.
Run: python -m namebridge.benchmark.score_eval [--build build/benchmark] [--limit 1000]
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

from namebridge.benchmark.baseline import KS, _read, _tokens, build_index
from namebridge.score import estimate, estimate_sound, weight
from namebridge.sound import sound_similarity  # noqa: F401 (used via score)
import json as _json
from pathlib import Path as _P
from namebridge.similarity import fold, jaro_winkler
from namebridge.tiebreak import neutral


def _rows(build):
    gold_r = {r["record_id"]: r for r in _read(build / "gold" / "records.jsonl")}
    public_r = {r["record_id"]: r for r in _read(build / "public" / "records.jsonl")}
    out = {}
    for rid, g in gold_r.items():
        if not g["searchable"]:
            continue
        p = public_r[rid]
        out[rid] = {"record_id": rid, "person": g["person"], "split": g["split"], "name": p["name"],
                    "sex": p.get("sex"), "claimed_origin": p.get("claimed_origin"),
                    "writer_language": p.get("writer_language")}
    return out


def evaluate(build, limit=1000, split="dev"):
    build = Path(build)
    rows = _rows(build)
    train = [r for r in rows.values() if r["split"] == "train"]
    params = estimate(train)
    packs = {k: _json.loads((_P(__file__).resolve().parents[3] / "data" / "packs" / f"{v}.json").read_text(encoding="utf-8"))
             for k, v in {"RW": "rw-kiny-2026.1", "BI": "bi-kirundi-2026.1", "CD": "cd-swc-ln-2026.1"}.items()}
    params = estimate_sound(params, train, packs)
    dev = [r for r in rows.values() if r["split"] == split]
    person_records = defaultdict(set)
    for r in dev:
        person_records[r["person"]].add(r["record_id"])
    by_id = {r["record_id"]: r for r in dev}
    cands = [(r["record_id"], r["person"], r["name"]) for r in dev]
    index = build_index(cands)

    gold_q = {q["query_id"]: q for q in _read(build / "gold" / "queries.jsonl")}
    public_q = {q["query_id"]: q for q in _read(build / "public" / "queries.jsonl")}
    queries = [qid for qid, g in sorted(gold_q.items())
               if g.get("split") == split and g["expected"] == "found" and g["sought_person"] in person_records]
    queries = queries[:limit]

    hits = {"jw": {k: 0 for k in KS}, "score": {k: 0 for k in KS}, "score_sound": {k: 0 for k in KS}}
    used = 0
    for qid in queries:
        sought = gold_q[qid]["sought_person"]
        q = {"name": public_q[qid]["sought"]["name"], "sex": public_q[qid]["sought"].get("sex")}
        pool = set()
        for tok in _tokens(q["name"]):
            pool.update(index.get(tok, ()))
        scored_jw, scored_score, scored_sound = [], [], []
        for i in pool:
            rid, person, name = cands[i]
            rec = by_id[rid]
            scored_jw.append((jaro_winkler(fold(q["name"]), fold(name)), rid, person))
            scored_score.append((weight(params, q, rec), jaro_winkler(fold(q["name"]), fold(name)), rid, person))
            scored_sound.append((weight(params, q, rec, use_sound=True), jaro_winkler(fold(q["name"]), fold(name)), rid, person))
        used += 1  # every query in the fixed list counts; a miss is a miss
        truth = person_records[sought]
        for key, ranked in (("jw", sorted(scored_jw, key=lambda s: (-s[0], neutral(qid, s[1])))),
                            ("score", sorted(scored_score, key=lambda s: (-s[0], -s[1], neutral(qid, s[2])))),
                            ("score_sound", sorted(scored_sound, key=lambda s: (-s[0], -s[1], neutral(qid, s[2]))))):
            top = [s[-2] for s in ranked[:max(KS)]]
            for k in KS:
                if truth & set(top[:k]):
                    hits[key][k] += 1
    return {"queries_in_pool": used,
            "recall_at": {m: {f"@{k}": round(hits[m][k] / used, 4) for k in KS} for m in ("jw", "score", "score_sound")},
            "parameters": {"m_name": round(params["m_name"], 4), "u_name_avg": round(params["u_name_avg"], 4),
                           "m_sex": round(params["m_sex"], 4), "u_sex": round(params["u_sex"], 4),
                           "m_sound": round(params["m_sound"], 4), "u_sound": round(params["u_sound"], 4)},
            "uses": "name and sex only; no age or birth year (G10 does not apply); parameters from train split"}


def main(argv):
    opt = lambda flag, default=None: argv[argv.index(flag) + 1] if flag in argv else default
    print(json.dumps(evaluate(opt("--build", "build/benchmark"), int(opt("--limit", 1000)), opt("--split", "dev")), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main(sys.argv[1:])
