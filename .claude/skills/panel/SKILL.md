---
name: panel
description: Create an expert panel using USF archetypes to analyze a task from multiple perspectives. Use when user needs multi-expert analysis, diverse perspectives, or thorough review of a complex topic.
argument-hint: <task-description>
---

# Expert Panel Analysis

Convene a domain-expert panel to analyze: **$ARGUMENTS**

The shipped forge synthesizes the panel for you — the 5 universal archetypes ×
the detected domain → concrete expert personas, each with a codified spawn-prompt. Stdlib only.

## The 5 Universal Archetypes

| ID | Name | Perspective |
|----|------|-------------|
| ARC-TH | Theoretical | Formal analysis, proofs, invariants |
| ARC-AD | Adversarial | Attack surface, red-team thinking |
| ARC-IM | Implementation | Engineering, optimization, scaling |
| ARC-ST | Strategic | Big picture, trade-offs, planning |
| ARC-QA | Quality | Testing, verification, edge cases |

## Steps

1. **Synthesize the panel** (prints the personas + their codified role-tag spawn-prompts):
   ```bash
   python3 engine/usf.py "$ARGUMENTS"
   ```
   Read the `EXPERT PANEL` block and the `CODIFIED SPAWN PROMPTS` block.

2. **Spawn each panel member** as a parallel subagent, using its codified prompt verbatim as the
   role brief. Give each the same task and let them analyze independently.

3. **Aggregate** per the plan's `aggregation` method (shown in the plan — e.g.
   `confidence_weighted_average`), and where the stakes warrant it, run the result through the
   `verify` skill for a hardened consensus check.

## Output

Each expert's perspective, then the aggregated synthesis with a confidence note and any dissent.
