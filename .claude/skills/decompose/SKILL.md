---
name: decompose
description: Break complex goals into actionable subtasks. Use for multi-step operations requiring planning.
argument-hint: <complex-goal>
---

# Goal Decomposition

Decompose goal: **$ARGUMENTS**

The shipped forge planner already decomposes a vision into a staged pipeline with a
recommended compute topology; this skill reads that structure out as a task DAG. Stdlib only.

## Steps

1. **Run the planner** and read the pipeline + compute recommendation:
   ```bash
   python3 engine/usf.py "$ARGUMENTS" --json
   ```

2. **Check the triage gate** (`triage.valid`). If the goal is over-broad (fails `scope`),
   split it into bounded sub-goals and re-run per sub-goal.

3. **Form the DAG** from the plan: the 6 pipeline stages are the backbone; the
   `compute_type`/`aggregation` tell you which sub-tasks run in parallel vs sequentially.

## Output Format

```
Goal: $ARGUMENTS   [triage: valid?]   compute: <type>
├── Phase 1: DETECT/CALIBRATE   [config]
├── Phase 2: META-PROMPT        [spawn the panel]
├── Phase 3: ELABORATE          [draft → Attack-Fix-Verify]  (parallel across panel)
├── Phase 4: VERIFY             [N chains → consensus]
└── Phase 5: RENDER             [assemble output]
```
