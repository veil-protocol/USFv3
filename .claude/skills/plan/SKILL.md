---
name: plan
description: Decompose a goal into actionable tasks with dependencies. Use for planning complex multi-step tasks.
argument-hint: <goal>
---

# Goal Planning

Plan: **$ARGUMENTS**

Runs the shipped forge planner, which turns a goal in any domain into a configured,
staged execution plan (domain, precision, compute topology, expert panel, 6-stage pipeline). Stdlib only.

## Steps

1. **Generate the plan:**
   ```bash
   python3 engine/usf.py "$ARGUMENTS" --json
   ```

2. **Read off the decomposition** from the plan:
   - `pipeline` — the DETECT → CALIBRATE → META-PROMPT → ELABORATE → VERIFY → RENDER stages;
   - `compute_type` + `aggregation` — the recommended topology (parallel / sequential / hivemind / …);
   - `expert_panel` — the voices to spawn; `verification_chains` — the depth.
   - `triage` — whether the goal is well-formed; if `valid` is false, split/narrow it before proceeding.

## Output

Report the staged plan: sub-steps with dependencies, execution order, the recommended
compute type, and the triage verdict.
