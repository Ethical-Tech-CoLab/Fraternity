"""Match decisions, challenge and correction (CONCEPT-IDEA §8 control 9; §13 question 10; week 9).

Every decision, challenge and reversal is an event in a hash-chained log (access.AuditLog), so
nothing is overwritten. The current state is worked out by replaying the events. A reversed
decision's dependents are flagged `needs_review`, so a correction reaches what depended on it.
Only caseworkers decide, challenge (any role may challenge via the caseworker queue) and reverse.
A confirmation needs non-name evidence (schema rule). Synthetic data only.
"""

from namebridge.access import AccessDenied, AuditLog
from namebridge.schema.case_graph import MATCH_DECISIONS, OTHER_EVIDENCE


class DecisionLog:
    def __init__(self, path):
        self.log = AuditLog(path)

    def _event(self, actor, event, **fields):
        if actor.get("role") != "caseworker":
            raise AccessDenied("only a caseworker can record, challenge or reverse a decision")
        return self.log.append({"event": event, "actor": actor["id"], **fields})

    def decide(self, actor, decision_id, pair, decision, evidence=(), reason="", depends_on=()):
        if decision not in MATCH_DECISIONS:
            raise ValueError(f"unknown decision {decision!r}")
        evidence = list(evidence)
        if decision == "confirmed" and not set(evidence) & OTHER_EVIDENCE:
            raise ValueError("a name alone never confirms a match; add non-name evidence")
        if not reason.strip():
            raise ValueError("a decision needs a reason")
        return self._event(actor, "decision", id=decision_id, pair=list(pair), decision=decision,
                           evidence=evidence, reason=reason.strip(), depends_on=list(depends_on))

    def challenge(self, actor, decision_id, reason):
        if not reason.strip():
            raise ValueError("a challenge needs a reason")
        return self._event(actor, "challenge", id=decision_id, reason=reason.strip())

    def reverse(self, actor, decision_id, new_decision, evidence=(), reason=""):
        if not reason.strip():
            raise ValueError("a reversal needs a reason")
        return self._event(actor, "reversal", id=decision_id, decision=new_decision,
                           evidence=list(evidence), reason=reason.strip())

    def state(self):
        """Current state per decision id, from the whole log. Dependents of a reversed decision
        are marked needs_review (they depended on something no longer believed)."""
        current, reversed_ids, depends = {}, set(), {}
        for e in self.log.entries():
            if e["event"] == "decision":
                current[e["id"]] = {"decision": e["decision"], "pair": e["pair"], "status": "active",
                                    "evidence": e["evidence"], "depends_on": e["depends_on"]}
                depends[e["id"]] = e["depends_on"]
            elif e["event"] == "challenge" and e["id"] in current:
                current[e["id"]]["status"] = "challenged"
            elif e["event"] == "reversal" and e["id"] in current:
                reversed_ids.add(e["id"])
                current[e["id"]].update(decision=e["decision"], status="reversed-to-" + e["decision"],
                                        evidence=e["evidence"])
        for did, deps in depends.items():
            if any(d in reversed_ids for d in deps) and did in current and current[did]["status"] == "active":
                current[did]["status"] = "needs_review"
        return current
