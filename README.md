<h1 align="center">USF v3 — REBORN</h1>
<p align="center"><strong>Unified Superintelligence Framework</strong></p>
<p align="center"><em>A universal product-forge: a vision in any domain goes in — a fully fleshed-out product comes out.</em></p>

---

## What USF is

USF is **not** a tool for one domain. It is a *methodology* that takes a rough
vision — a one-line goal in security, research, code, law, medicine, engineering,
science, anything — and transforms it, through meta-prompting and staged,
verified, multi-expert execution, into a finished artifact. Better than a single
pass ever could.

The template gallery and domain taxonomy are not the product. They are the
**receipts** — evidence that the same machinery produces a defensible product
whatever you point it at.

> This repository is the running realization of the published paper
> **"Bounded Self-Improvement in AI Reasoning — The USF Framework."**
> The paper is the *why*. This repo is *it actually runs*.

## The thesis: bounded self-improvement

The paper's contribution is that a sufficiently well-structured reasoning system
possesses **discoverable fixed points under self-analysis — provided its
capability scope stays constant.** Improvement converges to stability instead of
diverging. Expanding capability resets the equilibrium (the "cycle-4 spike":
adding 47 patterns from 8 sources at once re-opened attack surface and findings
jumped 5 → 14). So in USF v3, **capability scope is an explicit, versioned,
human-gated boundary** — the safety lever that makes self-improvement bounded.

## The pipeline (the heart)

```
  YOUR VISION  (any domain, any fidelity)
        │
        ▼
  [1] DETECT      read the intent, place it in the domain taxonomy
  [2] CALIBRATE   score CS/DC/AE/VA/TC → Precision Level (PL1–PL5) + compute + panel
  [3] META-PROMPT synthesize an expert panel from 5 archetypes × the domain
  [4] ELABORATE   draft → Attack-Fix-Verify → synthesize
  [5] VERIFY      independent chains, dependency-aware consensus, early-exit
  [6] RENDER      codified-output grammar, efficiency-tiered
        │
        ▼
  FULLY FLESHED-OUT PRODUCT
```

Steps 1–3 are the meta-prompting core: **USF writes the experts and the plan
from your seed.** Steps 4–5 harden a rough draft into something defensible.

## What's in the box

```
engine/          the wired product (stdlib, runs)
  calibrator.py    CS/DC/AE/VA/TC → PL (first real implementation; never coded before)
  usf.py           the planner: vision → configured, staged plan; loads the registry
  registry.yaml/.json  103 live specialist agents (+104 source-stubs pending) selected by domain
  archetypes/      the 5 universal archetypes (ARC-TH/AD/IM/ST/QA)
  codex.py         codified-output grammar + tiered/deduped context assembly
  verification.py  chains A–I, dependency-aware blind-vote consensus
  evolution/       capability-scope gate · version-lineage · bootstrap · oracle-meta loop · red-team cycle
  _harvested/      reference impls from prior versions, being progressively re-wired (not all on the live path yet)
SPEC/            the specification (core · precision · self-evolution · net-new-methods · evolution-log)
templates/       the 16-template library + domain exhibits   config/  .claude/  demos/
```

## Quickstart

```bash
python3 engine/usf.py "audit the key-exchange in our auth service"      # auto-configures
python3 engine/usf.py "write a deep research report on X" --precision 4 --json
python3 engine/usf.py --show-interface                                  # the control panel
python3 engine/calibrator.py                                            # calibrator self-test
```

Magic keywords steer precision inline: `ultrathink` → PL5, `think` → PL2, `eco` → PL1.

Drive a whole portfolio of projects from one manifest (the control plane):

```bash
./usf drive --list                  # the portfolio + each project's shape
./usf drive spec-corpus             # forge a calibrated plan for one vision
./usf drive --all                   # sweep every forge-shaped project
./usf drive --audit                 # manifest <-> disk drift
```

`usf drive` is a **planner/front-door**, not an autonomous executor — it emits
calibrated plans and *defers* on mature code / *refuses* on frozen specs rather
than produce confident filler. Scope + invariants: `SPEC/USF-AS-DRIVER.md`.

## Status

This is a **consolidation + wiring** release. The defining finding of the audit
was that every prior USF was ~80% specification and ~20% wired (efficiency
reported 0×, the calibrator was never coded, the template dir was empty, the
plan-mode hooks never existed). v3's commitment is the inverse: **specification
that runs** — every feature is either connected or honestly cut.

The core planner/spec/verification layer is wired and passes the self-test gate
(`run_tests.py`, all checks green); zero third-party dependencies (Python 3.10+ stdlib).
A full self-audit against every prior version found that some of the prior
versions' **runtime intelligence** (self-evolution behaviour, cross-session
memory, adaptive routing) shipped as **dormant reference copies** under
`engine/_harvested/`, not on the live path — remediation is in progress and this
table states the honest current status (see `SPEC/AUDIT.md`).

| Component | State |
|---|---|
| Precision calibrator (CS/DC/AE/VA/TC) | ✅ wired + tested (never coded before) |
| Specs + template library + archetypes | ✅ consolidated (byte-identical to richest sources) |
| Agent registry (103 live specialists + 104 source-stubs pending) | ✅ loaded + selected by domain |
| Planner / staged pipeline / interactive gate | ✅ wired + tested |
| Verification chains A–I (dependency-aware blind-vote) + Byzantine consensus | ✅ wired (f<n/3 fault tolerance; verdicts flagged if not byzantine-safe) |
| Codified-output grammar + efficiency (codex) | ✅ wired on the live path — planner emits codified spawn-prompts; TLDR L1–L5; tiktoken when available |
| Self-evolution: capability-scope gate · version-lineage · bootstrap · cycle harness | ✅ wired (reproduces the paper's convergence) |
| Self-evolution: memory-backed gates + cross-session reflexion store | ✅ wired (gates consult recorded outcomes; loop writes back — learning loop closed) |
| Self-evolution: SONA adaptive routing · session continuity ledger | ⏳ dormant in `_harvested/` → re-wiring (R6+) |
| Plan-mode hook | ✅ wired + tested |

Honesty note: `"207 agents"` means **103 fully-defined** specialist agents plus
**104 source-stub** entries whose definition files are not shipped. Reference
implementations under `engine/_harvested/` are being re-wired progressively, not
all on the live path yet.

## Lineage

**USF v3** is the third *generation*: gen-1 prototype → gen-2 the 4.x
specification framework (the paper's **4.1.1 SKYNET-HARDENED** release) → **gen-3
"REBORN" — this repo, the consolidation made to run.** Internal work between
gen-2 and gen-3 reached 6.9 (a hardened spine) and a 7.0 build that was abandoned;
v3 consolidates it. See `SPEC/LINEAGE.md`. OMEGA (the pentest engine) is a
separate solution, excluded by design.

MIT licensed.
