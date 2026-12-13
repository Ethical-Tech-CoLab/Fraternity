"""Stage 1 of matching: an internal shortlist of candidate records for a human cross-check.

Decided 12 Dec 2026 (DECISIONS_OPEN.md, two-stage matching):
- The list is internal. It is never shown to the person who asked, and it is never an identification.
- The list size is K = 20 by default (name-only recall@20 0.747 on dev).
- Abstention does not apply to this list. The cross-check (stage 2) is human and is outside the tool.
- Every entry is labelled as an unconfirmed lead. No contact or location is returned (SCOPE §4).

Standard library only. Synthetic data only this semester.
"""

from namebridge.similarity import fold, jaro_winkler
from namebridge.tiebreak import neutral

DEFAULT_K = 20
MIN_TOKEN = 3  # same tokenisation as namebridge.benchmark.baseline


def _tokens(name):
    return {t for t in fold(name).replace("-", " ").split() if len(t) >= MIN_TOKEN}
NOTICE = "Unconfirmed lead for a human cross-check. Not an identification. Do not contact or disclose from this list."


BONUS_WEIGHT = 0.05  # order only: a confidence bonus can move a candidate up, never remove one


def shortlist(query_name, records, k=DEFAULT_K, claim_weights=None):
    """records: iterable of (record_id, name). Returns up to k leads, best first, with a fixed notice.

    claim_weights: optional {record_id: weight in [0, 1]} from the confidence register (confidence.py).
    It adds a small bonus to the ORDER only. It never removes a candidate, and without it the
    ranking is exactly the name-only ranking.

    Ties are broken with the neutral hash, never with the record id (the 7 Dec leak).
    """
    if k < 1:
        raise ValueError("k must be at least 1")
    q = fold(query_name)
    qtoks = _tokens(query_name)
    # Only records sharing a token with the query are candidates, as in the baseline. Without this gate,
    # near-miss records with no shared token can push the true record out of the top k (0.711 vs 0.747).
    weights = claim_weights or {}
    scored = [(jaro_winkler(q, fold(name)) + BONUS_WEIGHT * weights.get(rid, 0.0), neutral(query_name, rid), rid)
              for rid, name in records if qtoks & _tokens(name)]
    scored.sort(key=lambda s: (-s[0], s[1]))
    return {
        "status": "unconfirmed_lead",
        "notice": NOTICE,
        "k": k,
        "leads": [{"rank": i + 1, "record_id": rid, "order_score": round(score, 4)}
                  for i, (score, _, rid) in enumerate(scored[:k])],
    }
