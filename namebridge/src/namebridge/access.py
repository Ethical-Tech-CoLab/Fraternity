"""Access control and audit log for protected case records (CONCEPT-IDEA.md §8 controls 1, 2, 7, 8, 9).

Standard library only. Synthetic data only this semester (SCOPE.md §4; DATA_RULES.md DR-0).

- Role separation (control 2): three roles. `public` reads nothing about cases. `advocate`
  (family or advocate) reads ordinary cases only. `caseworker` reads ordinary cases, and
  protected cases only with a stated purpose. Law enforcement and governments have no role
  at all (G2, SCOPE.md §2).
- Protected routing (control 7): a protected case never appears in an ordinary search, for any
  role. Only a caseworker, with a stated purpose, can read it by id.
- Retention (control 9): a case past `retain_until` cannot be read. Deletion is a separate step.
- Audit (control 9): every attempt is logged, allowed or refused. The log is a hash chain: each
  entry carries the hash of the one before, so editing or removing an entry breaks `verify_log`.
  Entries hold ids and outcomes only, never names, so the log does not copy case data.
"""

import hashlib
import json
from datetime import date
from pathlib import Path

ROLES = {"public", "advocate", "caseworker"}
PURPOSES = {"tracing", "family_restoration", "identification"}  # control 1: purpose limitation
# Roles allowed to read protected cases by id (control 2). Everyone else gets a refusal.
PROTECTED_READERS = {"caseworker"}
ORDINARY_READERS = {"advocate", "caseworker"}


class AccessDenied(Exception):
    pass


def _today(today=None):
    return today or date.today()


def _is_protected(case):
    return case["route"] == "protected" or bool(case.get("protected_flags"))


def _expired(case, today):
    return date.fromisoformat(case["retain_until"]) < today


class AuditLog:
    """Append-only JSON lines, one hash-chained entry per attempt."""

    def __init__(self, path):
        self.path = Path(path)

    def _last_hash(self):
        if not self.path.exists():
            return "0" * 64
        last = None
        for line in self.path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                last = json.loads(line)
        return last["hash"] if last else "0" * 64

    def append(self, entry):
        entry = dict(entry, prev=self._last_hash())
        entry["hash"] = hashlib.sha256(json.dumps(entry, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        with self.path.open("a", encoding="utf-8") as f:
            f.write(json.dumps(entry, sort_keys=True, ensure_ascii=False) + "\n")
        return entry

    def entries(self):
        if not self.path.exists():
            return []
        return [json.loads(line) for line in self.path.read_text(encoding="utf-8").splitlines() if line.strip()]


def verify_log(path):
    """True if no entry was edited, removed or reordered. Returns (ok, first_bad_index)."""
    prev = "0" * 64
    for i, entry in enumerate(AuditLog(path).entries()):
        body = {k: v for k, v in entry.items() if k != "hash"}
        if entry.get("prev") != prev:
            return False, i
        digest = hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode("utf-8")).hexdigest()
        if digest != entry.get("hash"):
            return False, i
        prev = entry["hash"]
    return True, None


class CaseStore:
    """Synthetic case records with access checks. `cases` is a list of CaseRecord dicts."""

    def __init__(self, cases, log, today=None):
        self.cases = {c["id"]: c for c in cases}
        self.log = log
        self.today = today

    def _log(self, actor, action, case_id, purpose, outcome, reason=""):
        self.log.append({"at": _today(self.today).isoformat(), "actor": actor["id"], "role": actor["role"],
                         "action": action, "case": case_id, "purpose": purpose, "outcome": outcome,
                         "reason": reason})

    def search(self, actor, folded_name):
        """Ordinary search. Protected cases are never returned, whatever the role."""
        if actor["role"] not in ORDINARY_READERS:
            self._log(actor, "search", None, None, "refused", "role may not search cases")
            raise AccessDenied("this role cannot search cases")
        today = _today(self.today)
        hits = []
        for case in self.cases.values():
            if _is_protected(case) or _expired(case, today):
                continue
            if folded_name in {n.casefold() for n in case.get("names", [])}:
                hits.append(case["id"])
        self._log(actor, "search", None, None, "allowed", f"{len(hits)} ordinary hits")
        return sorted(hits)

    def read(self, actor, case_id, purpose):
        """Read one case. Logs the attempt whatever the outcome."""
        case = self.cases.get(case_id)
        if case is None:
            self._log(actor, "read", case_id, purpose, "refused", "no such case")
            raise AccessDenied("no such case")
        if purpose not in PURPOSES:
            self._log(actor, "read", case_id, purpose, "refused", "purpose not allowed")
            raise AccessDenied("purpose must be one of the allowed purposes")
        protected = _is_protected(case)
        allowed_roles = PROTECTED_READERS if protected else ORDINARY_READERS
        if actor["role"] not in allowed_roles:
            self._log(actor, "read", case_id, purpose, "refused", "role not allowed for this route")
            raise AccessDenied("this role cannot read this case")
        if _expired(case, _today(self.today)):
            self._log(actor, "read", case_id, purpose, "refused", "retention period ended")
            raise AccessDenied("this case has passed its retention date")
        self._log(actor, "read", case_id, purpose, "allowed", "protected route" if protected else "ordinary route")
        return case
