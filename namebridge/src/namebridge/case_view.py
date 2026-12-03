"""Local explanation view for a pair of cases (CONCEPT-IDEA §5.7, §8 controls 8 and 9; week 9).

A static HTML page, built on the access checks: the reviewer sees the minimum view of each case,
the sensitive fields only as a count (their values are not in the page), the decision history with
its challenges and reversals, and the status "needs review" where a correction reached a decision.
Changes are made with the caseworker commands, not from the page, so the page never writes.
Synthetic data only. All text from records is escaped.
"""

import html

from namebridge.access import SENSITIVE_FIELDS


def _e(value):
    return html.escape("" if value is None else str(value), quote=True)


def _case_block(store, actor, case_id, purpose):
    minimum = store.view_minimum(actor, case_id, purpose)
    hidden = sorted(f for f in SENSITIVE_FIELDS if f in store.cases[case_id])
    names = "".join(f"<li>{_e(n)}</li>" for n in minimum["names"]) or "<li><em>no name recorded</em></li>"
    flags = ", ".join(minimum["protected_flags"]) or "none"
    hidden_note = (f"{len(hidden)} sensitive field(s) hidden; a caseworker can open one with a stated reason"
                   if hidden else "no sensitive fields")
    return (f"<section class='case'><h2>Case {_e(case_id)}</h2>"
            f"<p>Route: <strong>{_e(minimum['route'])}</strong> · flags: {_e(flags)} · "
            f"keep until {_e(minimum['retain_until'])}</p>"
            f"<ul>{names}</ul><p class='hidden'>{_e(hidden_note)}</p></section>")


def _decision_block(state, decisions, pair):
    rows = []
    for did, info in sorted(state.items()):
        if sorted(info["pair"]) != sorted(pair):
            continue
        rows.append(f"<tr><td>{_e(did)}</td><td>{_e(info['decision'])}</td>"
                    f"<td>{_e(info['status'])}</td><td>{_e(', '.join(info['evidence']) or 'none')}</td></tr>")
    body = "".join(rows) or "<tr><td colspan='4'><em>no decision recorded for this pair</em></td></tr>"
    return ("<section class='decision'><h2>Decisions</h2><table>"
            "<tr><th>id</th><th>decision</th><th>status</th><th>evidence</th></tr>"
            f"{body}</table></section>")


def render_pair(store, decisions, actor, pair, purpose="tracing"):
    """HTML for two cases and the decisions about them. `decisions` is a corrections.DecisionLog."""
    if len(pair) != 2:
        raise ValueError("a pair has two cases")
    blocks = "".join(_case_block(store, actor, cid, purpose) for cid in pair)
    state = decisions.state()
    return ("<!doctype html><html lang='en'><meta charset='utf-8'>"
            "<title>NameBridge pair view (synthetic)</title>"
            "<style>body{font:15px system-ui;margin:24px;max-width:960px}"
            ".case{border:1px solid #ccc;border-radius:6px;padding:12px;margin:8px 0}"
            ".hidden{color:#555;font-size:13px}table{border-collapse:collapse}"
            "td,th{border:1px solid #ddd;padding:4px 8px;text-align:left}</style>"
            "<body><h1>Pair view</h1><p>Synthetic data. Read-only: decisions are recorded by a caseworker.</p>"
            f"{blocks}{_decision_block(state, decisions, pair)}</body></html>")
