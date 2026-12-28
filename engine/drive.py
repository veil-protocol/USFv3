#!/usr/bin/env python3
"""
usf drive — the portfolio control plane.

Reads the portfolio manifest (portfolio.json, built from portfolio.yaml) and runs
the real forge planner (usf.plan) per project to emit a calibrated execution plan.
This is the "default planning front door": one manifest line → a full plan (domain,
precision, expert panel, pipeline, codified spawn-prompts) with zero per-task human
configuration.

HONEST SCOPE (verified by the PL5 panel — see SPEC/USF-AS-DRIVER.md):
  - drive emits PLANS; it does NOT autonomously execute projects or build products,
    and it does NOT replace human review of the output.
  - It only runs the forge for forge-shaped work (greenfield-forge / tool-extend).
    For mature-maintain and frozen-spec projects it DEFERS / REFUSES rather than
    emit a generic, confident, useless plan (the Adversary's anti-theater gate).
  - The win it delivers is the elimination of per-task configuration + prompt-
    authoring labor, amortized across the portfolio — a bounded, multiplicative
    gain, not an "exponential" or "autonomous" one.

Stdlib only. Usage:
  python3 engine/drive.py --list
  python3 engine/drive.py <project> [--json]
  python3 engine/drive.py --all [--json]
  python3 engine/drive.py --audit        # manifest <-> disk drift
"""

from __future__ import annotations

import argparse
import functools
import json
import pathlib
import sys
from dataclasses import asdict

import usf
import triage as _triage

_PORTFOLIO_PATH = pathlib.Path(__file__).with_name("portfolio.json")
_PORTFOLIO_LOCAL = pathlib.Path(__file__).with_name("portfolio.local.json")  # private, git-ignored
_REPO_BASE = pathlib.Path(__file__).resolve().parent.parent                  # usf-public/

FORGEABLE = {"greenfield-forge", "tool-extend"}          # shapes the forge may plan
SHAPES = FORGEABLE | {"mature-maintain", "frozen-spec"}
VALID_DOMAINS = {"auto", "T.SEC", "T.SEC.CRY", "T.DEV", "T.DEV.SEC", "T.AI",
                 "S.SCI", "F.FIN", "L.LAW", "L.LAW.REG", "M.MED", "M.MED.SURG",
                 "E.ENG", "E.ENG.AER", "E.ENG.NUC", "B.BIZ"}
_REQUIRED = ("name", "path", "shape", "domain", "goal", "state", "vision")


def _count_eliminated(p: dict, plan) -> int:
    """Honest count of per-vision config decisions the forge made that a human would
    OTHERWISE have had to set by hand — counted with real cardinality, so it varies
    across the portfolio instead of being a fixed constant.

    Each item below is a distinct choice a human configuring this run would face:
    detect the domain (only if not declared), calibrate precision (only if not
    hinted), pick a compute type and a model tier, select a template (only if one
    applies), and choose EACH expert persona, EACH specialist, and EACH
    verification chain. The authored spawn-prompts are reported separately
    (prompts_authored) — they are generated artifacts, not config decisions.
    """
    n = 0
    n += 1 if p.get("domain") in (None, "", "auto") else 0   # domain detection
    n += 1 if p.get("precision_hint") is None else 0         # precision calibration
    n += 1                                                    # compute type
    n += 1                                                    # model tier
    n += 1 if plan.template else 0                            # template selection
    n += len(plan.expert_panel)                               # each expert persona
    n += len(plan.specialists)                                # each specialist
    n += len(plan.verification_chains)                        # each verification chain
    return n


@functools.lru_cache(maxsize=1)
def _manifest() -> dict:
    # prefer the user's private local manifest; fall back to the committed example.
    path = _PORTFOLIO_LOCAL if _PORTFOLIO_LOCAL.exists() else _PORTFOLIO_PATH
    try:
        return json.loads(path.read_text())
    except Exception:
        return {"root": "", "projects": []}


def load_portfolio() -> list[dict]:
    """Load + VALIDATE at the door (fail loud, never silently plan for garbage)."""
    m = _manifest()
    root = m.get("root", "")
    projects = m.get("projects", [])
    seen: set[str] = set()
    for p in projects:
        missing = [k for k in _REQUIRED if not p.get(k)]
        if missing:
            raise ValueError(f"portfolio entry {p.get('name', '?')!r} missing {missing}")
        if p["name"] in seen:
            raise ValueError(f"duplicate portfolio entry name {p['name']!r}")
        seen.add(p["name"])
        if p["shape"] not in SHAPES:
            raise ValueError(f"{p['name']}: bad shape {p['shape']!r} (one of {sorted(SHAPES)})")
        if p["domain"] not in VALID_DOMAINS:
            raise ValueError(f"{p['name']}: bad domain {p['domain']!r}")
        if len((p.get("vision") or "").strip()) < 12:
            raise ValueError(f"{p['name']}: vision too thin — refusing to plan on garbage")
        hint = p.get("precision_hint")
        if hint is not None and hint not in (1, 2, 3, 4, 5):
            raise ValueError(f"{p['name']}: precision_hint must be 1-5, got {hint!r}")
        rootp = pathlib.Path(root)
        if not rootp.is_absolute():
            rootp = _REPO_BASE / rootp            # example (relative root) resolves against the repo
        pp = pathlib.Path(p["path"])
        ap = pp if pp.is_absolute() else rootp / pp
        p["_abs_path"] = str(ap)
        p["_path_exists"] = ap.is_dir()
    return projects


def _find(name: str) -> dict:
    for p in load_portfolio():
        if p["name"] == name:
            return p
    valid = ", ".join(p["name"] for p in load_portfolio())
    raise KeyError(f"no portfolio project {name!r}. valid: {valid}")


def drive_one(name: str) -> dict:
    """Drive one project: forge a plan if forge-shaped, else defer/refuse honestly."""
    p = _find(name)
    base = {"project": p["name"], "path": p["_abs_path"], "path_exists": p["_path_exists"],
            "shape": p["shape"], "state": p["state"], "goal": p["goal"], "vision": p["vision"]}

    if not p["_path_exists"]:
        return {**base, "deferred": True, "reason": "path does not exist on disk (manifest drift)"}

    if p["shape"] not in FORGEABLE:
        why = {"mature-maintain": "mature codebase — use targeted review / direct prompting, "
                                  "not greenfield synthesis",
               "frozen-spec": "under a standing do-not-build rule — the forge must not "
                              "propose implementation"}[p["shape"]]
        return {**base, "deferred": True, "reason": why}

    # Triage GATE (not advisory here): a vision that fails syntax/semantic/scope is
    # not plannable as-is, so the driver refuses rather than forge on garbage.
    tri = _triage.triage(p["vision"])
    if not tri["valid"]:
        return {**base, "deferred": True,
                "reason": f"triage gate failed ({', '.join(tri['failed'])}) — "
                          f"vision not plannable as-is"}

    domain = None if p["domain"] in (None, "", "auto") else p["domain"]
    plan = usf.plan(p["vision"], domain=domain, precision=p.get("precision_hint"))
    d = asdict(plan)
    return {**base, "deferred": False,
            "domain_declared": p["domain"], "domain_detected": plan.domain,
            "precision": plan.precision_level, "precision_label": plan.precision_label,
            "compute": plan.compute_type, "model": plan.model, "template": plan.template,
            "panel": [f"{e['archetype']}:{e['persona']}" for e in plan.expert_panel],
            "specialists": [s["id"] for s in plan.specialists],
            "chains": plan.verification_chains, "total_agents": plan.total_agents,
            "codified_prompts": plan.codified_prompts,
            "decisions_eliminated": _count_eliminated(p, plan),
            "prompts_authored": len(plan.codified_prompts), "plan": d}


def drive_all() -> list[dict]:
    return [drive_one(p["name"]) for p in load_portfolio()]


def audit() -> dict:
    """Manifest <-> disk drift: dead manifest paths + unlisted project dirs."""
    m = _manifest()
    root = pathlib.Path(m.get("root", ""))
    listed = {p["name"] for p in load_portfolio()}
    missing = [p["name"] for p in load_portfolio() if not p["_path_exists"]]
    orphans = []
    if root.is_dir():
        for child in sorted(root.iterdir()):
            if child.is_dir() and child.name not in listed \
               and ((child / "README.md").exists() or (child / ".git").exists()) \
               and not child.name.startswith((".", "USF-", "usf-", "omega")):
                orphans.append(child.name)
    return {"listed": len(listed), "missing_paths": missing, "orphan_dirs": orphans}


# ---------------------------------------------------------------- rendering
_BAR = "═" * 72


def render_list() -> str:
    out = [_BAR, "  USF v3 · PORTFOLIO (usf drive)", _BAR]
    for p in load_portfolio():
        mark = "✓" if p["shape"] in FORGEABLE else "·"
        miss = "" if p["_path_exists"] else "  ⚠ MISSING PATH"
        out.append(f"  {mark} {p['name']:<28} {p['shape']:<16} {p['domain']:<9} {p['state']}{miss}")
    out += [_BAR, f"  {sum(1 for p in load_portfolio() if p['shape'] in FORGEABLE)} forge-shaped "
            f"· {sum(1 for p in load_portfolio() if p['shape'] not in FORGEABLE)} deferred (mature/frozen)", _BAR]
    return "\n".join(out)


def render_one(r: dict) -> str:
    out = [_BAR, f"  DRIVE · {r['project']}   [{r['shape']} · {r['state']}]", _BAR,
           f"  goal   : {r['goal']}", f"  vision : {r['vision']}"]
    if r["deferred"]:
        out += [f"  → DEFERRED: {r['reason']}", _BAR]
        return "\n".join(out)
    out += [f"  domain : {r['domain_declared']} → {r['domain_detected']}",
            f"  precision: PL{r['precision']} ({r['precision_label']}) · compute {r['compute']} · {r['model']}",
            f"  template : {r['template'] or '(generic pipeline)'}",
            f"  panel  : {', '.join(r['panel']) or '(none)'}",
            f"  specialists: {', '.join(r['specialists']) or '(none for this domain)'}",
            f"  chains : {', '.join(r['chains'])} · {r['total_agents']} agents",
            f"  >> {r['decisions_eliminated']} human config-decisions eliminated · "
            f"{r['prompts_authored']} spawn-prompts authored for this vision",
            _BAR]
    return "\n".join(out)


def render_sweep(reports: list[dict]) -> str:
    forged = [r for r in reports if not r["deferred"]]
    out = [_BAR, "  USF v3 · PORTFOLIO SWEEP (usf drive --all)", _BAR]
    for r in reports:
        if r["deferred"]:
            out.append(f"  · {r['project']:<28} DEFERRED — {r['reason'][:44]}")
        else:
            out.append(f"  ✓ {r['project']:<28} PL{r['precision']} {r['domain_detected']:<9} "
                       f"{r['compute']:<10} {len(r['panel'])}exp/{len(r['chains'])}chain "
                       f"→ {r['decisions_eliminated']} elim")
    tot = sum(r["decisions_eliminated"] for r in forged)
    tot_p = sum(r["prompts_authored"] for r in forged)
    out += [_BAR,
            f"  {len(forged)} projects driven · {len(reports) - len(forged)} deferred · "
            f"{tot} total config-decisions eliminated · {tot_p} spawn-prompts authored this sweep",
            f"  (amortized: eliminated once per project, every re-invocation — bounded & "
            f"multiplicative, not autonomous)", _BAR]
    return "\n".join(out)


def render_audit(a: dict) -> str:
    out = [_BAR, "  USF v3 · PORTFOLIO AUDIT (drift)", _BAR,
           f"  manifest entries : {a['listed']}",
           f"  dead paths       : {', '.join(a['missing_paths']) or 'none'}",
           f"  orphan dirs (on disk, not in manifest): {len(a['orphan_dirs'])}"]
    for o in a["orphan_dirs"]:
        out.append(f"      - {o}")
    out.append(_BAR)
    return "\n".join(out)


# ---------------------------------------------------------------- CLI
def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(prog="usf drive", description="USF v3 portfolio control plane")
    ap.add_argument("project", nargs="?", help="drive a single project by name")
    ap.add_argument("--all", action="store_true", help="drive every project (portfolio sweep)")
    ap.add_argument("--list", action="store_true", help="list the portfolio")
    ap.add_argument("--audit", action="store_true", help="report manifest <-> disk drift")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args(argv)

    if args.list:
        print(render_list()); return 0
    if args.audit:
        a = audit()
        print(json.dumps(a, indent=2) if args.json else render_audit(a)); return 0
    if args.all:
        reports = drive_all()
        print(json.dumps(reports, indent=2) if args.json else render_sweep(reports))
        return 0 if all(r["deferred"] or r.get("plan") for r in reports) else 1
    if args.project:
        r = drive_one(args.project)
        print(json.dumps(r, indent=2) if args.json else render_one(r))
        return 0
    ap.error("give a project name, or --all / --list / --audit")


if __name__ == "__main__":
    sys.exit(main())
