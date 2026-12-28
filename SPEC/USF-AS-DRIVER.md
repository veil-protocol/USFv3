# USF v3 as Driver — the portfolio control plane

How USF becomes the engine that advances a portfolio of AI projects — stated at
the scope it can actually defend. Forged at PL5 by the four-archetype panel
(Theorist / Adversary / Implementer / Quality), whose independent perspectives
converged on the bounded form below. The grandiose form ("exponential force
driving *all* projects, makes human prompting *not worth it*") was rejected by
the panel as a re-run of the discredited OMEGA over-claim; this is the version
that survives verification.

## What it is

`usf drive` is the **default planning front door** for forge-shaped work. The
human edits one manifest line (vision + acceptance + scope) in
`engine/portfolio.yaml`; the driver runs the real forge planner (`usf.plan`) and
emits a calibrated execution plan — domain, precision, expert panel, pipeline,
codified spawn-prompts — with zero per-task human configuration.

```
  ./usf drive --list        # the portfolio
  ./usf drive <project>     # forge a plan for one vision
  ./usf drive --all         # portfolio sweep
  ./usf drive --audit       # manifest <-> disk drift
```

## The honest lever

The win is **relocating the human from the inner loop to the endpoints**. In
manual mode the human is on the critical path at every step (choose precision,
approach, experts, verification depth, structure, author each prompt). The forge
collapses that per-task configuration cost to a constant — the human supplies
only *vision* and *acceptance*. Throughput then scales with compute and
parallelism instead of human attention.

The gain is **bounded and multiplicative**, roughly `k_config × N_parallel ×
(1+r)^t`: a per-task configuration collapse (Amdahl-capped by the residual
human fraction), portfolio concurrency (linear in N, capped by human
acceptance-review bandwidth), and a self-improvement term that is *logistic*
(ceiling-capped by the base model and the available ground truth). It stacks, so
it feels large — but it is not literally exponential, and calling it that is the
error this project exists to avoid.

## Interface contract and invariants

> The human declares **WHAT** and **when-acceptable**; the forge decides **HOW**,
> executes, and proves; the human adjudicates.

- **I1 Vision-sovereignty** — the forge never invents the acceptance criteria it
  grades itself against. External ground truth only.
- **I2 Plan determinism** — `(state, vision)` maps to a reproducible, auditable plan.
- **I3 Verification independence** — chains verify against acceptance, never grade
  their own output; and consensus is treated as *agreement, not truth* outside
  domains that have a real checker (tests, lint, schema validation).
- **I4 Capability-scope monotonicity** — improvement stays within declared scope;
  silent scope or authority expansion is forbidden and requires human ratification.
- **I5 State legibility** — every choice (why this PL, which panel, which verdict)
  is logged and inspectable.
- **I6 Bounded autonomy / reversibility** — actions are reversible or gated. This
  is load-bearing for security-sensitive projects, where auto-execution is a
  higher risk class than drafting a plan.

## Shape-aware dispatch (the anti-theater gate)

Most of the portfolio is **not** forge-shaped, and running a synthesis planner on
it produces confident filler. Each manifest entry carries a `shape`, and the
driver acts on it:

| shape | driver behavior |
|---|---|
| `greenfield-forge` | full forge plan (build from a spec/idea) |
| `tool-extend` | full forge plan, scoped to the extension |
| `mature-maintain` | **defers** — mature code wants targeted review / direct work, not synthesis |
| `frozen-spec` | **refuses** — states the standing constraint (e.g. a spec under a do-not-build-until-reviewed rule) instead of proposing a build |

## The boundary — where direct prompting still wins

The forge earns its overhead in the **specifiable middle**: tasks complex enough
that configuration amortizes, specifiable enough that acceptance is checkable, in
domains with decomposable, verifiable expertise. It loses at both tails, and
there the right move is to prompt directly:

1. **Novel vision formation** — the forge amplifies a vision; it cannot originate
   the one worth having.
2. **Taste / acceptance judgment** — if you could fully specify acceptance you'd
   have solved the problem; the residue is where human judgment lives.
3. **Ambiguous goals** — autonomous decomposition pays full elaboration cost on a
   wrong branch; a cheap clarifying turn beats it.
4. **Trivial one-off tasks** — below a complexity threshold the config/panel/verify
   overhead is pure deadweight.
5. **No real specialists / no ground truth** — a synthesized panel can be many
   voices of one prior, and consensus then measures agreement, not correctness.

## The boundary statement (binding)

> USF drive is a **planner / control-plane**: it turns each portfolio vision into
> a calibrated, verifiable execution *plan* (domain, precision, panel, pipeline,
> codified spawn-prompts). It does not autonomously execute those plans or build
> the products, and it does not replace human review of the output. It eliminates
> the per-task *configuration and prompt-authoring* labor, not the judgment about
> whether the result is correct. The bound is: every capability named here is
> wired and covered by a passing `run_tests.py` check; anything aspirational is
> labeled as such.

## Claims this document must never make

Kept in a fenced block so the honesty self-test can strip it and verify the prose
above stays clean of these tokens:

```text
Forbidden (none of these describe usf drive):
  "fully autonomous" · "zero human in the loop" · "fire-and-forget"
  "replaces human judgment" · "makes human review unnecessary"
  "superintelligence" · "unbounded" · "infinite context"
  "10x faster" / "Nx faster" (as a benchmarked claim)
  "self-improving without limits" · "exponential" (as a literal measured speedup)
```

## Acceptance (tested)

`run_tests.py` gates the driver: the manifest loads and every path exists; a
forge-shaped project yields a real, structurally-complete `Plan`; `--all` covers
every entry; **plans genuinely vary across the portfolio** (the keystone — if they
didn't, the driver would be a constant stamper and the thesis false); mature/frozen
shapes defer rather than emit a plan; and this document contains the boundary
statement and none of the forbidden tokens in its prose.
