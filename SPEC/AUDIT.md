# USF v3 — Consolidation Audit & Remediation Roadmap

A full audit compared USF v3 against all prior versions (USF-2, USF-4.0, usf-7,
usf-infrastructure, omega spec, covert-channels) to check whether consolidation
preserved the prior versions' capability. This is the honest result.

## Verdict

**Preserved / improved** (the spec and the planner came across, and some things
got *better*):
- Verification — the orthogonal-chain / non-circularity idea became
  dependency-aware weights + correlated-pair discount + **blind-vote anti-Sybil**.
  A genuine gain over every prior version.
- Spec corpus byte-identical (engines, 8.7K-line master spec, MAL spec,
  phase-templates, full template library).
- Precision calibrator built for real (never coded before).
- Planner ergonomics / interactive gate — richer than any prior dashboard.
- Convergence reproduction — honest (recorded replay + real governance loop on a
  scripted stimulus; no overclaim).

**Lost in the first cut** (prior versions' *running intelligence* shipped dormant
or as prose):
1. 207-agent library was **orphaned** (loaded by nothing); "207" is really 103
   live + 104 source-stubs. → **FIXED:** planner now loads `registry.json` and
   selects specialists by domain; claim corrected.
2. Self-evolution `oracle_meta` gates were `return True` stubs; the real learning
   (learning-daemon, Byzantine consensus, continuity-ledger) sat unwired.
3. Efficiency (`codex.py`) was not called by the runner → 1.0× in practice; and
   simpler than usf-7's efficiency suite (no tiktoken, no cross-session dedup).
4. Three TITAN engines prose-only: Horizon (24h sessions), Reflexion (memory),
   Triage (4-stage validation).
5. Error taxonomy gutted 200→58 codes.
6. Minor: 2 generic config blocks over-excluded; `supervisor_worker`/`map_reduce`
   cut; auto-detection table hidden; plan-mode hook over-triggered on tool text.

## Remediation roadmap (status)

| ID | Item | Status |
|----|------|--------|
| R1 | Integrity: correct overstated claims + fix hook over-trigger | ✅ done |
| R2 | Wire `registry.json` into the planner (real agent selection) | ✅ done |
| R3 | Put `codex` on the live path; restore token-count / TLDR depth | ✅ done |
| R4 | Wire Byzantine consensus into `verification.py` | ✅ done |
| R5 | Give `oracle_meta` a real memory store + real gates (Reflexion/learning) | ✅ done |
| R6 | Session persistence (`--session` + continuity ledger) | ✅ done |
| R7 | Port Triage + Horizon TITAN engines | ✅ done |
| R8 | Reclaim generic config (hardening/routing) · restore error categories · minor fixes | ✅ done |

**All 8 remediation items complete.** The self-audit's findings are closed: the
agent registry is loaded/selected, codex is on the live path, verification has
Byzantine consensus, oracle_meta has a real memory store + real gates, session
persistence + Triage + Horizon are wired, the over-excluded config is reclaimed
(`config/hardening.yaml`), the error taxonomy is restored (197 codes), and the
minor fixes landed. Self-test: 19/19.

Still honestly dormant (tracked, not claimed as wired): SONA adaptive routing and
the richer RAG-injecting spawner + multi-signal (ECE-calibrated) domain detector
— these remain in `engine/_harvested/` behind the capability-scope gate.

The guiding rule for remediation: **a claim becomes true by wiring, not by
softening the words.** Until an item is wired, this repo describes it as dormant.
