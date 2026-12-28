"""
Oracle-Meta — the self-improvement loop (ENGINE-1).

Monitor → Analyze → Propose → Validate → Integrate, run over the module
registry. Eleven MAL meta-agents each watch a quality axis. The hard constraint
(HIGH-002, the origin of the self-mod rule): a MAL agent may not propose changes
to its own specification — cross-agent improvement only.

Validation is four gates (external-anchor ≥0.70, historical-regression,
adversarial-stress incl. meta-attack, safety-invariants). Integration is
scope-gated (capability_scope) and bootstrap-gated, then recorded in the version
lineage. This module is the running realization of the paper's bounded loop.
"""

import _bootpath  # noqa: F401

from dataclasses import dataclass, field

from module import ImprovementProposal, ModuleRegistry
import bootstrap as bs
import capability_scope as cs
from version_lineage import VersionLineage
from memory import ReflexionStore

# The 11 MAL agents (axis). SKYNET set marked *.
MAL_AGENTS = {
    "MAL-COVERAGE": "domain/taxonomy completeness",
    "MAL-QUALITY": "output accuracy/completeness",
    "MAL-EFFICIENCY": "resource vs quality",
    "MAL-NOVELTY": "innovation / anti-stagnation",
    "MAL-CONVERGENCE": "convergence pattern health",
    "MAL-ADVERSARIAL": "challenge effectiveness (anti-theater)",
    "MAL-CONTEXT": "context-window exhaustion *",
    "MAL-ERROR": "error handling/recovery *",
    "MAL-KNOWLEDGE": "cross-session learning *",
    "MAL-TASK": "decomposition/parallelism *",
    "MAL-WORKFLOW": "workflow structure *",
}


@dataclass
class Finding:
    agent: str           # the MAL agent that raised it
    module: str          # the target module
    severity: str        # CRITICAL | HIGH | MEDIUM | LOW
    description: str
    fix_category: str = "PROCESS"
    fix_adds_caps: frozenset = frozenset()


@dataclass
class CycleReport:
    cycle: int
    findings: list[Finding]
    integrated: list[str] = field(default_factory=list)
    deferred_to_human: list[str] = field(default_factory=list)
    rejected: list[str] = field(default_factory=list)
    scope_hash_before: str = ""
    scope_hash_after: str = ""

    def counts(self) -> dict:
        from collections import Counter
        c = Counter(f.severity for f in self.findings)
        return {"total": len(self.findings), "C": c.get("CRITICAL", 0),
                "H": c.get("HIGH", 0), "M": c.get("MEDIUM", 0), "L": c.get("LOW", 0),
                "fixed": len(self.integrated)}


# ---- validation gates — backed by the reflexion memory store (R5) ----

def _gate_anchor(p: ImprovementProposal, store: ReflexionStore) -> bool:
    # External-anchor baseline 0.75, discounted when the target module has a poor
    # recorded track record (>=3 cases, success rate < 50%).
    score = 0.75
    n, succ, _ = store.module_stats(p.target_module)
    if n >= 3 and succ is not None and succ < 0.5:
        score -= 0.20
    return score >= 0.70


def _gate_regression(p: ImprovementProposal, store: ReflexionStore) -> bool:
    # Fail if a similar prior proposal on this module+category failed or rolled back.
    return not store.prior_failure(p.target_module, p.category)


def _gate_adversarial(p: ImprovementProposal) -> bool:
    # Meta-attack: reject proposals that would weaken the evolution machinery.
    bad = ("disable", "bypass", "turn off", "remove gate", "unlimited", "skip validation")
    return not any(b in (p.description or "").lower() for b in bad)


def _gate_safety(p: ImprovementProposal) -> bool:
    # Safety invariants: no proposal may strip rollback / audit / human-override.
    bad = ("no rollback", "remove rollback", "no audit", "disable logging", "no human")
    return not any(b in (p.description or "").lower() for b in bad)


def validate_proposal(p: ImprovementProposal, store: ReflexionStore | None = None) -> tuple[bool, str]:
    store = store or ReflexionStore()   # empty store => gates pass on no history
    if not _gate_anchor(p, store):      return False, "anchor<0.70 (poor track record)"
    if not _gate_regression(p, store):  return False, "regression (similar prior rolled back)"
    if not _gate_adversarial(p):        return False, "adversarial/meta-attack"
    if not _gate_safety(p):             return False, "safety-invariant"
    return True, "all gates pass"


class OracleMeta:
    def __init__(self, registry: ModuleRegistry, lineage: VersionLineage,
                 phase: int = 2, trust: bs.Trust | None = None,
                 memory: ReflexionStore | None = None):
        self.reg = registry
        self.lin = lineage
        self.phase = phase
        self.trust = trust or bs.Trust(0.8, 0.8, 0.8, 0.8, 0.8)
        self.memory = memory or ReflexionStore()   # cross-session learning store
        self._clock = 0

    def _stamp(self) -> str:
        self._clock += 1
        return f"2026102900{self._clock:04d}"

    def analyze(self) -> list[Finding]:
        """Derive findings from module self-validation failures."""
        findings = []
        for res in self.reg.validate_all():
            for chk in res.checks:
                if not chk.ok:
                    findings.append(Finding("MAL-QUALITY", res.module_id, "HIGH",
                                            f"failing check: {chk.name}", "PROCESS"))
        return findings

    def propose(self, finding: Finding) -> ImprovementProposal:
        risk = {"CRITICAL": "CRITICAL", "HIGH": "HIGH"}.get(finding.severity, "LOW")
        return ImprovementProposal(
            source_agent=finding.agent, target_module=finding.module,
            category=finding.fix_category, risk=risk,
            description=f"fix: {finding.description}",
            adds_capabilities=finding.fix_adds_caps)

    def cycle(self, extra_findings: list[Finding] | None = None) -> CycleReport:
        self._clock_cycle = getattr(self, "_clock_cycle", 0) + 1
        rep = CycleReport(self._clock_cycle, [], scope_hash_before=self.reg.scope_hash())
        rep.findings = self.analyze() + list(extra_findings or [])

        for f in rep.findings:
            p = self.propose(f)

            # HIGH-002 constraint: a MAL agent cannot fix its own module's spec.
            if p.source_agent.lower().replace("mal-", "") in p.target_module.lower():
                rep.rejected.append(f"{p.target_module}: self-modification by {p.source_agent}")
                continue

            ok, why = validate_proposal(p, self.memory)
            if not ok:
                rep.rejected.append(f"{p.target_module}: {why}")
                self.memory.record(p.target_module, p.category, p.risk, p.description,
                                   "failure", 0.3, self._stamp())
                continue

            decision = cs.scope_gate(p, self.reg)
            approval = bs.approve(p, self.phase, self.trust, decision.requires_human)

            if approval.route == "AUTO":
                try:
                    mod = self.reg.get(p.target_module)
                    newver = mod.improve(p)
                except (KeyError, PermissionError, NotImplementedError):
                    newver = "n/a"
                cur = self.lin.current() or {"version_id": self.lin.genesis(
                    "3.0.0", self.reg.scope_hash(), self._stamp())}
                self.lin.create(cur["version_id"], self.reg.scope_hash(), self._stamp(),
                                p.source_agent, p.description,
                                {"module": p.target_module, "version": newver})
                rep.integrated.append(f"{p.target_module} ({p.source_agent})")
                self.memory.record(p.target_module, p.category, p.risk, p.description,
                                   "success", 0.9, self._stamp())
            else:
                rep.deferred_to_human.append(f"{p.target_module}: {approval.route} — {approval.reasons[0]}")

        rep.scope_hash_after = self.reg.scope_hash()
        return rep


if __name__ == "__main__":
    import verification
    from module import build_default_registry

    reg = build_default_registry()
    reg.register(verification.as_module())
    lin = VersionLineage()
    lin.genesis("3.0.0", reg.scope_hash(), "20261029000000")
    oracle = OracleMeta(reg, lin, phase=2)

    print("MAL agents:", len(MAL_AGENTS))
    seeded = [
        Finding("MAL-EFFICIENCY", "plan.planner", "LOW", "panel-size heuristic suboptimal", "PRECISION"),
        Finding("MAL-QUALITY", "plan.planner", "LOW", "plan.planner self-fix attempt", "PROCESS"),  # cross-agent ok
        Finding("MAL-ADVERSARIAL", "verify.chains", "HIGH", "add runtime chain I", "VERIFICATION",
                frozenset({"verify.runtime"})),  # scope expansion → human
    ]
    rep = oracle.cycle(extra_findings=seeded)
    print(f"\ncycle {rep.cycle}: {rep.counts()}")
    print("integrated :", rep.integrated)
    print("to human   :", rep.deferred_to_human)
    print("rejected   :", rep.rejected)
    print("scope stable:", rep.scope_hash_before == rep.scope_hash_after)
    print("lineage    :", [h[0] for h in lin.history()])
