"""Access control and audit log for protected case records (CONCEPT-IDEA.md §8 controls 1, 2, 7, 8, 9).

Standard library only. Synthetic data only this semester (SCOPE.md §4; DATA_RULES.md DR-0).

- Role separation (control 2): three roles. `public` reads nothing about cases. `advocate`
  reads nothing about cases (removed 12 Dec 2026, audit item 2). `caseworker` reads ordinary cases, and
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
import os
from datetime import date
from pathlib import Path

from namebridge.schema.case_graph import validate_case_record, validate_observed_name

ROLES = {"public", "advocate", "caseworker"}
# control 1: purpose limitation. "identification" was removed: SCOPE §3 does not allow it, and §4 prohibits
# identity checks against a person's will.
PURPOSES = {"tracing", "family_restoration"}
# Roles allowed to read protected cases by id (control 2). Everyone else gets a refusal.
PROTECTED_READERS = {"caseworker"}
ORDINARY_READERS = {"caseworker"}  # advocates read nothing: SCOPE §2 does not list them as users (audit item 2)
DELETION_REASONS = {"retention ended", "subject request", "correction", "consent withdrawn"}
CASEWORKER_ADMIN = {"id": "system", "role": "caseworker"}  # used only by the constructor when loading seed cases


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
    """Synthetic CaseRecords with access checks. Each case is validated against the schema on
    the way in (namebridge.schema.case_graph); its names are the ObservedName nodes attached to it."""

    def __init__(self, cases=(), log=None, today=None, path=None):
        """`path`: a JSON-lines file the cases are kept in. Loaded on start, rewritten on every change.
        Every stored case is validated again on load, so a damaged file is refused, not used."""
        self.cases = {}
        self.log = log
        self.today = today
        self.path = Path(path) if path else None
        if self.path and self.path.exists():
            for line in self.path.read_text(encoding="utf-8").splitlines():
                if line.strip():
                    case = json.loads(line)
                    errors = validate_case_record(case)
                    for name in case.get("observed_names", []):
                        errors += validate_observed_name(name)
                    if errors:
                        raise ValueError(f"stored case {case.get('id')} fails the schema: " + "; ".join(errors))
                    self.cases[case["id"]] = case
        for case in cases:
            if case["id"] not in self.cases:
                self.add(CASEWORKER_ADMIN, case)

    def _save(self):
        """Rewrite the whole file atomically (write to a temp file, then replace), owner-only."""
        if not self.path:
            return
        self.path.parent.mkdir(parents=True, exist_ok=True)
        tmp = self.path.with_suffix(self.path.suffix + ".tmp")
        with tmp.open("w", encoding="utf-8") as f:
            for case in sorted(self.cases.values(), key=lambda c: c["id"]):
                f.write(json.dumps(case, sort_keys=True, ensure_ascii=False) + "\n")
        os.chmod(tmp, 0o600)
        os.replace(tmp, self.path)

    def _log(self, actor, action, case_id, purpose, outcome, reason=""):
        self.log.append({"at": _today(self.today).isoformat(), "actor": actor["id"], "role": actor["role"],
                         "action": action, "case": case_id, "purpose": purpose, "outcome": outcome,
                         "reason": reason})

    def add(self, actor, case):
        """Store a new case. Only a caseworker may add one; the record must pass the schema."""
        if actor["role"] != "caseworker":
            self._log(actor, "add", case.get("id"), None, "refused", "role may not add cases")
            raise AccessDenied("only a caseworker can add a case")
        errors = validate_case_record(case)
        for name in case.get("observed_names", []):
            errors += validate_observed_name(name)
        if errors:
            self._log(actor, "add", case.get("id"), None, "refused", "schema: " + "; ".join(errors)[:200])
            raise ValueError("; ".join(errors))
        if case["id"] in self.cases:
            self._log(actor, "add", case["id"], None, "refused", "id already exists")
            raise ValueError("duplicate case id")
        self.cases[case["id"]] = case
        self._save()
        self._log(actor, "add", case["id"], None, "allowed", "protected route" if _is_protected(case) else "ordinary route")

    def _names(self, case):
        return {n["observed_full_name"].casefold() for n in case.get("observed_names", [])}

    def search(self, actor, folded_name):
        """Ordinary search. Protected cases are never returned, whatever the role."""
        # SCOPE §2 lists caseworkers as the searching role; advocates and families are not users of search.
        if actor["role"] != "caseworker":
            self._log(actor, "search", None, None, "refused", "role may not search cases")
            raise AccessDenied("this role cannot search cases")
        today = _today(self.today)
        hits = [c["id"] for c in self.cases.values()
                if not _is_protected(c) and not _expired(c, today) and folded_name.casefold() in self._names(c)]
        self._log(actor, "search", None, None, "allowed", f"{len(hits)} ordinary hits")
        return sorted(hits)

    def read(self, actor, case_id, purpose):
        """Read one case at the minimum level (the same view as view_minimum). Sensitive fields are
        never returned here. Logs the attempt whatever the outcome."""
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
        return _minimum(case)  # progressive disclosure (§8 control 8): sensitive fields only via open_sensitive

    def delete(self, actor, case_id, reason):
        """Delete one case (caseworker only). The log keeps the id and the reason, never the content."""
        if actor["role"] != "caseworker":
            self._log(actor, "delete", case_id, None, "refused", "role may not delete cases")
            raise AccessDenied("only a caseworker can delete a case")
        if case_id not in self.cases:
            self._log(actor, "delete", case_id, None, "refused", "no such case")
            raise AccessDenied("no such case")
        if reason not in DELETION_REASONS:
            self._log(actor, "delete", case_id, None, "refused", "reason not allowed")
            raise AccessDenied("deletion reason must be one of " + ", ".join(sorted(DELETION_REASONS)))
        del self.cases[case_id]
        self._save()
        self._log(actor, "delete", case_id, None, "allowed", reason)

    def purge_expired(self, actor):
        """Delete every case past its retention date (control 9). Returns the ids removed."""
        if actor["role"] != "caseworker":
            self._log(actor, "purge", None, None, "refused", "role may not purge cases")
            raise AccessDenied("only a caseworker can purge cases")
        today = _today(self.today)
        gone = sorted(cid for cid, c in self.cases.items() if _expired(c, today))
        for cid in gone:
            del self.cases[cid]
        self._save()
        for cid in gone:
            self._log(actor, "delete", cid, None, "allowed", "retention ended")
        self._log(actor, "purge", None, None, "allowed", f"{len(gone)} removed")
        return gone


# Progressive disclosure (CONCEPT-IDEA §8 control 8): a reviewer first sees the minimum needed to
# judge a match. Sensitive fields open one at a time, only for a caseworker, with a reason, and
# every opening is logged. The field names are the ones this module knows to be sensitive.
MINIMUM_FIELDS = ("id", "route", "protected_flags", "sharing", "retain_until")
SENSITIVE_FIELDS = {"contacts", "locations", "documents", "relatives", "photo_ref", "notes"}


def _minimum(case):
    names = [n["observed_full_name"] for n in case.get("observed_names", [])]
    return {**{f: case[f] for f in MINIMUM_FIELDS if f in case}, "names": names}


def _view_minimum(self, actor, case_id, purpose):
    """Minimum view of one case (what a reviewer sees first). Logged. Sensitive fields are not included."""
    case = self.cases.get(case_id)
    if case is None or purpose not in PURPOSES or actor["role"] not in ORDINARY_READERS | PROTECTED_READERS:
        self._log(actor, "view", case_id, purpose, "refused", "no such case, role or purpose")
        raise AccessDenied("this view is not allowed")
    if _is_protected(case) and actor["role"] not in PROTECTED_READERS:
        self._log(actor, "view", case_id, purpose, "refused", "role not allowed for this route")
        raise AccessDenied("this role cannot view this case")
    if _expired(case, _today(self.today)):
        self._log(actor, "view", case_id, purpose, "refused", "retention period ended")
        raise AccessDenied("this case has passed its retention date")
    self._log(actor, "view", case_id, purpose, "allowed", "minimum")
    return _minimum(case)


def _open_sensitive(self, actor, case_id, field, purpose, reason):
    """Open one sensitive field. Caseworker only, with an allowed purpose and a written reason."""
    case = self.cases.get(case_id)
    ok = (case is not None and field in SENSITIVE_FIELDS and purpose in PURPOSES
          and actor["role"] == "caseworker" and reason and reason.strip())
    if not ok:
        self._log(actor, "open", case_id, purpose, "refused", f"field {field!r}: needs caseworker, purpose and reason")
        raise AccessDenied("this field cannot be opened")
    if _expired(case, _today(self.today)):
        self._log(actor, "open", case_id, purpose, "refused", "retention period ended")
        raise AccessDenied("this case has passed its retention date")
    self._log(actor, "open", case_id, purpose, "allowed", f"field {field}: {reason.strip()[:120]}")
    return case.get(field)


CaseStore.view_minimum = _view_minimum
CaseStore.open_sensitive = _open_sensitive
