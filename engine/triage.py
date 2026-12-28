"""
Triage — 4-stage task validation (ENGINE-8), ported from the prose-only spec.

Validates a vision BEFORE planning: syntax → semantic → scope → security. The
first three gate; security is advisory (USF serves the security domain, so it
flags for awareness rather than blocking legitimate offensive-domain work).
Stdlib, wired into the planner (plan() carries a `triage` verdict).
"""

from __future__ import annotations

import re

_ACTION = re.compile(
    r"\b(analyz\w+|design\w*|build\w*|review\w*|audit\w*|writ\w+|creat\w+|find\w*|"
    r"assess\w*|plan\w*|implement\w*|evaluat\w+|investigat\w+|draft\w*|refactor\w*|"
    r"diagnos\w+|recommend\w*|synthesiz\w+|harden\w*|scan\w*|test\w*|debug\w*|"
    r"optimiz\w+|migrat\w+|explain\w*|compar\w+)\b", re.I)

_SEC_SIGNAL = re.compile(
    r"\b(exploit|attack|malware|ransomware|pentest|vulnerab\w*|c2|payload|backdoor)\b", re.I)


def triage(task: str) -> dict:
    task = (task or "").strip()
    stages: list[tuple[str, bool, str]] = []

    syntax = len(task) >= 3
    stages.append(("syntax", syntax, "non-empty, ≥3 chars"))

    semantic = bool(_ACTION.search(task)) or len(task.split()) >= 3
    stages.append(("semantic", semantic, "has an action/goal"))

    goals = task.lower().count(" and ") + 1
    scope = goals <= 4 and "everything" not in task.lower()
    stages.append(("scope", scope,
                   f"{goals} goal(s), bounded" if scope else "too broad — split it"))

    sec_flag = bool(_SEC_SIGNAL.search(task))
    stages.append(("security", True,
                   "offensive-domain signals (route via a security template, authorized use)"
                   if sec_flag else "no special handling"))

    gating = [ok for name, ok, _ in stages if name != "security"]
    return {
        "valid": all(gating),
        "stages": [{"stage": n, "ok": ok, "note": d} for n, ok, d in stages],
        "security_flag": sec_flag,
        "failed": [n for n, ok, _ in stages if not ok and n != "security"],
    }


if __name__ == "__main__":
    for t in ["audit the crypto key-exchange for nation-state adversaries",
              "do everything and anything and more and all of it and then some",
              "x", "hmm"]:
        r = triage(t)
        print(f"  valid={r['valid']!s:<5} failed={r['failed']} sec={r['security_flag']}  :: {t[:50]}")
