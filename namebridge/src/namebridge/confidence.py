"""Confidence register for claims about a case (decided 13 Dec 2026).

- Each claim (name, region of origin, age, relationship, other) has a level: low, medium or high.
- Claims given by a person, or estimated by a model, start at LOW. Only an independent evidence
  reference lifts a level. The evidence itself stays outside the tool (a file number in the caseworker's
  folder); this register stores the reference, never the content.
- A level can also fall, when evidence is contested. Every change is recorded.
- A level changes only the ORDER of the internal shortlist. It never removes a candidate.
- Values are not shown to the person who asked; only the level is.
- Synthetic data only this semester (SCOPE §4).
"""

LEVELS = ("low", "medium", "high")
SOURCES = {"self_stated": "low", "model_estimate": "low", "document": "medium", "third_party": "medium"}
ORDER_WEIGHT = {"low": 0.0, "medium": 0.5, "high": 1.0}


class ConfidenceError(ValueError):
    pass


class Register:
    def __init__(self):
        self.claims = {}   # (case_id, field) -> dict
        self.log = []

    def add(self, case_id, field, value, source, actor):
        if source not in SOURCES:
            raise ConfidenceError(f"unknown source {source!r}")
        key = (case_id, field)
        if key in self.claims:
            raise ConfidenceError("claim already registered; use raise_level or contest")
        level = SOURCES[source]
        self.claims[key] = {"value": value, "source": source, "level": level, "evidence": []}
        self._log(actor, case_id, field, "added", None, level, None)
        return level

    def raise_level(self, case_id, field, evidence_ref, actor):
        claim = self._claim(case_id, field)
        if not evidence_ref or not str(evidence_ref).strip():
            raise ConfidenceError("an evidence reference is required to raise a level")
        i = LEVELS.index(claim["level"])
        if i == len(LEVELS) - 1:
            raise ConfidenceError("already at the highest level")
        old, new = claim["level"], LEVELS[i + 1]
        claim["level"] = new
        claim["evidence"].append(str(evidence_ref))
        self._log(actor, case_id, field, "raised", old, new, str(evidence_ref))
        return new

    def contest(self, case_id, field, reason, actor):
        claim = self._claim(case_id, field)
        if not reason or not str(reason).strip():
            raise ConfidenceError("a reason is required to lower a level")
        i = LEVELS.index(claim["level"])
        if i == 0:
            return "low"
        old, new = claim["level"], LEVELS[i - 1]
        claim["level"] = new
        self._log(actor, case_id, field, "lowered", old, new, str(reason)[:80])
        return new

    def level(self, case_id, field):
        return self._claim(case_id, field)["level"]

    def weight(self, case_id, field):
        """Order weight only. Never used to remove a candidate."""
        return ORDER_WEIGHT[self.level(case_id, field)]

    def public_view(self, case_id):
        """What the requester may see: fields and levels, never values or references."""
        return {field: c["level"] for (cid, field), c in self.claims.items() if cid == case_id}

    def _claim(self, case_id, field):
        try:
            return self.claims[(case_id, field)]
        except KeyError:
            raise ConfidenceError("no such claim") from None

    def _log(self, actor, case_id, field, action, old, new, detail):
        self.log.append({"actor": actor, "case": case_id, "field": field, "action": action,
                         "from": old, "to": new, "detail": detail})
