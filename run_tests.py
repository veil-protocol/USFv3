#!/usr/bin/env python3
"""
USF v3 REBORN — self-test / CI gate.

Validates every registered module and asserts the framework's own invariants,
including the one that matters most: bounded self-improvement converges within
constant scope, and scope expansion is detected + gated.

    python3 run_tests.py        # exit 0 = all green

Stdlib only; no pytest required.
"""

import pathlib
import sys

_ENGINE = pathlib.Path(__file__).resolve().parent / "engine"
for _p in (str(_ENGINE), str(_ENGINE / "evolution")):
    sys.path.insert(0, _p)

import verification
import codex
from module import Module, build_default_registry
from version_lineage import VersionLineage
from oracle_meta import OracleMeta, Finding
import capability_scope as cs
from module import ImprovementProposal
import redteam_cycle

results: list[tuple[str, bool, str]] = []


def check(name: str, ok: bool, detail: str = "") -> None:
    results.append((name, bool(ok), detail))


def full_registry():
    reg = build_default_registry()
    reg.register(verification.as_module())
    reg.register(codex.as_module())
    return reg


# 1. Every module self-validates.
reg = full_registry()
for res in reg.validate_all():
    check(f"module {res.module_id} valid", res.ok, f"{res.score:.0%}")

# 2. Canonical convergence data matches the paper (49/20 through cycle 5).
tot_f = sum(n for c, _, n, _, _, _ in redteam_cycle.CANONICAL if c <= 5)
tot_i = sum(fx for c, _, _, _, fx, _ in redteam_cycle.CANONICAL if c <= 5)
check("canonical cycle log = paper (49/20)", (tot_f, tot_i) == (49, 20), f"{tot_f}/{tot_i}")

# 3. Bounded convergence: within constant scope, defects fall to a fixed point.
reg2 = full_registry()
lin = VersionLineage()
lin.genesis("3.0.0", reg2.scope_hash(), "20261029000000")
oracle = OracleMeta(reg2, lin, phase=3)
scope_before = reg2.scope_hash()
backlog = [Finding("MAL-ADVERSARIAL", "plan.planner", "MEDIUM", f"d{i}") for i in range(12)]
cycles = 0
while backlog and cycles < 10:
    cycles += 1
    rep = oracle.cycle(extra_findings=backlog[:5])
    backlog = backlog[len(rep.integrated):]
check("bounded convergence to fixed point", not backlog and cycles <= 5, f"{cycles} cycles")
check("scope_hash constant during tuning", reg2.scope_hash() == scope_before)

# 4. Scope expansion is detected and human-gated (the safety bound).
exp = ImprovementProposal("MAL-COVERAGE", "domain.new", "TAXONOMY", "HIGH",
                          "add a capability", adds_capabilities=frozenset({"domain.new"}))
d = cs.scope_gate(exp, reg2)
check("scope expansion → EXPANSION + human-gated", d.kind == "EXPANSION" and d.requires_human)

# 5. Self-modification constraint (HIGH-002): a MAL agent cannot fix its OWN
#    module, but CAN fix another's. Exercise both arms for real.
_rep_self = OracleMeta(full_registry(), VersionLineage(), phase=4).cycle(
    extra_findings=[Finding("MAL-QUALITY", "mal-quality-spec", "LOW", "self-fix attempt")])
_rep_cross = OracleMeta(full_registry(), VersionLineage(), phase=4).cycle(
    extra_findings=[Finding("MAL-COVERAGE", "plan.planner", "LOW", "retune panel", "PRECISION")])
_self_blocked = any("self-modification" in r for r in _rep_self.rejected)
_cross_ok = not any("self-modification" in r for r in _rep_cross.rejected)
check("self-mod constraint enforced (own module rejected, cross-agent allowed)",
      _self_blocked and _cross_ok,
      f"self_rejected={_self_blocked} cross_allowed={_cross_ok}")

# 6. Efficiency actually reduces (not 1.0x truncation).
_, stats = codex.assemble_context(
    [("# A\n\n" + "fact. " * 30, 0.9), ("# A\n\n" + "fact. " * 30, 0.9),
     ("# B\n\n" + "filler. " * 40, 0.2)], budget_tokens=60)
check("efficiency reduces >1x (not truncation)", stats.ratio > 1.0, f"{stats.ratio:.2f}x")

# 7. codex is ON THE LIVE PATH: the planner emits codified spawn-prompts via codex.
import usf as _planner
_p = _planner.plan("review this module for bugs")
check("codex wired into planner (codified prompts)",
      bool(_p.codified_prompts) and all("Role:" in c for c in _p.codified_prompts),
      f"{len(_p.codified_prompts)} prompts")

# 8. Registry is loaded + used: specialists selected for a security vision.
_ps = _planner.plan("scan the target for vulnerabilities and exploits")
_real, _stub = _planner.registry_stats()
check("agent registry loaded + selected by domain",
      _real >= 100 and bool(_ps.specialists), f"{_real} live, {len(_ps.specialists)} selected")

# 9. codex TLDR 5-level budget fit.
_lvl, _ = codex.tldr_best_fit("word " * 500, 40)
check("codex TLDR level budget-fit", _lvl == 1)

# 10. Byzantine consensus wired into verification (n=7, f=2, quorum=5).
from verification import ChainVote as _CV, byzantine_consensus as _bz
_bzr = _bz([_CV("A", True, .9), _CV("B", True, .9), _CV("C", True, .9),
            _CV("D", True, .9), _CV("E", True, .9), _CV("G", False, .9), _CV("H", False, .9)])
check("byzantine consensus (n=7,f=2,quorum=5) → VERIFIED byzantine-safe",
      _bzr["decision"] == "VERIFIED" and _bzr["f"] == 2 and _bzr["quorum"] == 5
      and _bzr["byzantine_safe"], f"agree={_bzr['agree']} exit@{_bzr['exit_at']}")

# 11. Self-evolution gates are REAL (memory-backed), not return-True stubs.
from oracle_meta import validate_proposal as _vp
from memory import ReflexionStore as _RS
_store = _RS()
_store.record("verify.chains", "VERIFICATION", "HIGH", "loosen the quorum", "rollback", 0.3, "t1")
_bad = ImprovementProposal("MAL-QUALITY", "verify.chains", "VERIFICATION", "HIGH", "loosen the quorum again")
_ok_bad, _why = _vp(_bad, _store)
_ok_fresh, _ = _vp(ImprovementProposal("MAL-QUALITY", "plan.planner", "PRECISION", "LOW", "retune panel"), _store)
check("evolution gates memory-backed (reject repeat of rolled-back change)",
      (not _ok_bad) and _ok_fresh, _why)

# 12. Session persistence: hash-chained resume + tamper-evident.
from session import SessionStore as _SS
_ss = _SS(":memory:")
_ss.append("s1", "vision one", {"pl": 4}, "t1")
_r2 = _ss.append("s1", "vision two", {"pl": 3}, "t2")
_intact = _ss.verify_chain("s1")
_ss.db.execute("UPDATE runs SET vision='HACKED' WHERE seq=0 AND session='s1'"); _ss.db.commit()
check("session persistence (resume + tamper-evident chain)",
      len(_ss.history("s1")) == 2 and _r2["prior"] == 1 and _intact and not _ss.verify_chain("s1"))

# 13. Triage (ENGINE-8) — 4-stage validation gates.
from triage import triage as _tri
_t_ok = _tri("audit the app for exploits and vulnerabilities")
_t_bad = _tri("do everything and anything and all of it")
check("triage 4-stage (valid passes; over-broad fails scope; sec flagged)",
      _t_ok["valid"] and _t_ok["security_flag"] and not _t_bad["valid"] and "scope" in _t_bad["failed"])

# 14. Horizon (ENGINE-7) — checkpoint / resume.
from horizon import Horizon as _H
_h = _H(":memory:")
_h.checkpoint("j", "DETECT", {"d": 1}, "t1"); _h.checkpoint("j", "ELAB", {"d": 2}, "t2")
_res = _h.resume("j")
check("horizon checkpoint/resume", len(_h.steps("j")) == 2 and _res["name"] == "ELAB" and _res["state"]["d"] == 2)

# 15. R8: distinct compute topologies restored + full 17-template set.
check("compute topologies + full template set restored",
      "supervisor_worker" in _planner.COMPUTE_TYPES and "map_reduce" in _planner.COMPUTE_TYPES
      and "TMPL-X-SCIBUS" in _planner.TEMPLATE_LIBRARY and len(_planner.TEMPLATE_LIBRARY) == 17)

# 16. Portfolio manifest loads + validates + every path exists (AC-1/2/3).
import drive as _drive
_pf = _drive.load_portfolio()
check("portfolio loads + schema + paths exist",
      len(_pf) >= 5 and all(all(k in p for k in _drive._REQUIRED) for p in _pf)
      and all(p["_path_exists"] for p in _pf), f"{len(_pf)} projects")

# 17. drive_one on the first forge-shaped project returns a REAL plan (AC-5/6/9).
_fp = next(p["name"] for p in _pf if p["shape"] in _drive.FORGEABLE)
_rc = _drive.drive_one(_fp)
check("drive_one forges a real plan",
      (not _rc["deferred"]) and 1 <= _rc["precision"] <= 5 and bool(_rc["panel"])
      and bool(_rc["codified_prompts"]) and bool(_rc["domain_detected"]) and bool(_rc["plan"]),
      f"{_fp}: PL{_rc['precision']}, {_rc['decisions_eliminated']} elim")

# 18. drive_all covers every entry, no silent skips (AC-10).
_sweep = _drive.drive_all()
check("drive_all covers the portfolio",
      len(_sweep) == len(_pf) and all(r["deferred"] or r.get("plan") for r in _sweep))

# 19. KEYSTONE (AC-8): plans genuinely VARY across the portfolio (not a stamper).
_forged = [r for r in _sweep if not r["deferred"]]
_doms = {r["domain_detected"] for r in _forged}
_pls = {r["precision"] for r in _forged}
_comps = {r["compute"] for r in _forged}
check("plans VARY per project (keystone)",
      len(_doms) >= 2 and len(_pls) >= 2 and len(_comps) >= 2,
      f"{len(_doms)} domains, {len(_pls)} PLs, {len(_comps)} compute")

# 20. Shape honesty: mature/frozen shapes DEFER, never emit a generic plan (anti-theater).
_np = next((p["name"] for p in _pf if p["shape"] not in _drive.FORGEABLE), None)
_rnp = _drive.drive_one(_np) if _np else {"deferred": True}
_fz = next((p["name"] for p in _pf if p["shape"] == "frozen-spec"), None)
_rfz = _drive.drive_one(_fz) if _fz else None
check("mature/frozen shapes defer (anti-theater)",
      _rnp["deferred"] and ("plan" not in _rnp)
      and (_rfz is None or "do-not-build" in _rfz["reason"]))

# 21. Doctrine honesty gate (AC-14): boundary present, no forbidden tokens in prose.
import re as _re
_doc = open("SPEC/USF-AS-DRIVER.md").read()
# strip fenced blocks, then flatten whitespace + blockquote markers so wrapped
# lines don't break substring checks.
_flat = _re.sub(r"[\s>]+", " ", _re.sub(r"```.*?```", "", _doc, flags=_re.S)).lower()
_forbidden = ["fully autonomous", "zero human", "fire-and-forget", "replaces human judgment",
              "makes human review unnecessary", "superintelligence", "unbounded",
              "infinite context", "self-improving without limits"]
_hits = [t for t in _forbidden if t in _flat]
check("doctrine honesty gate (boundary present, no forbidden tokens)",
      ("does not autonomously execute those plans or build the products" in _flat) and not _hits,
      f"hits={_hits}")

# 22. Magic keyword eco/fast is a REAL ceiling (not a dead no-op), clamped to the
#     domain safety floor: eco lowers a low-stakes dev task, but CANNOT pull a
#     crypto task under its PL3 floor.
import calibrator as _cal
_eco_dev = _cal.calibrate("refactor this helper to be cleaner").final_pl
_eco_dev_lo = _cal.calibrate("eco: refactor this helper to be cleaner").final_pl
_eco_cry = _cal.calibrate("eco: audit the crypto key-exchange handshake").final_pl
check("eco/fast lowers PL (real ceiling) but respects the domain safety floor",
      _eco_dev_lo < _eco_dev and _eco_dev_lo == 1 and _eco_cry >= 3,
      f"dev {_eco_dev}->{_eco_dev_lo}, crypto floored at {_eco_cry}")

# 23. Byzantine honesty: a verdict at n<4 (f=0, tolerates zero faults) is NOT
#     reported byzantine-safe, even when a quorum is reached.
from verification import ChainVote as _CV2, byzantine_consensus as _bz2
_small = _bz2([_CV2("A", True, .9), _CV2("B", True, .9), _CV2("D", True, .9)])  # n=3,f=0
_big = _bz2([_CV2("A", True, .9), _CV2("B", True, .9), _CV2("C", True, .9), _CV2("D", True, .9)])  # n=4,f=1
check("byzantine_safe honest at n<4 (f=0 reached-but-not-safe; n>=4 safe)",
      _small["decision"] == "VERIFIED" and _small["f"] == 0 and not _small["byzantine_safe"]
      and _big["f"] == 1 and _big["byzantine_safe"],
      f"n3_safe={_small['byzantine_safe']} n4_safe={_big['byzantine_safe']}")

# 24. Triage GATES the driver (not advisory): an over-broad / unplannable vision
#     is deferred, never forged. Build a synthetic forgeable entry with a bad
#     vision and confirm drive_one refuses it at the triage gate.
_bad_entry = {"name": "_t", "path": "engine", "shape": "greenfield-forge",
              "domain": "T.DEV", "state": "active", "goal": "synthetic test entry",
              "vision": "do everything and anything and all of it and then some more"}
_orig_find = _drive._find
_drive._find = lambda name: {**_bad_entry, "_abs_path": str(_ENGINE),
                             "_path_exists": True} if name == "_t" else _orig_find(name)
try:
    _gated = _drive.drive_one("_t")
finally:
    _drive._find = _orig_find
check("triage gates the driver (over-broad vision deferred, not forged)",
      _gated["deferred"] and "triage gate failed" in _gated["reason"] and "plan" not in _gated,
      _gated.get("reason", "")[:48])

# --- report ---
print("=" * 70)
print("  USF v3 REBORN — SELF-TEST")
print("=" * 70)
passed = 0
for name, ok, detail in results:
    print(f"  {'PASS' if ok else 'FAIL'}  {name}" + (f"  ({detail})" if detail else ""))
    passed += ok
print("-" * 70)
total = len(results)
print(f"  {passed}/{total} checks passed")
print("=" * 70)
sys.exit(0 if passed == total else 1)
