---
name: archetype
description: Select agent persona for specialized operations. Use to configure agent behavior and expertise.
argument-hint: <task-or-domain>
---

# Agent Archetype Selection

Configure an expert persona for: **$ARGUMENTS**

USF's personas are synthesized, not hard-coded: one of the 5 universal archetypes
× the detected domain → a concrete expert with a codified role-tag brief. The shipped
planner does this synthesis. Stdlib only.

## The 5 Universal Archetypes

| ID | Name | Mode |
|----|------|------|
| ARC-TH | Theoretical | constructive_analysis |
| ARC-AD | Adversarial | destructive_analysis |
| ARC-IM | Implementation | constructive_engineering |
| ARC-ST | Strategic | holistic_synthesis |
| ARC-QA | Quality Assurance | verification_validation |

## Steps

1. **Synthesize the personas** for the task's domain (prints personas + codified prompts):
   ```bash
   python3 engine/usf.py "$ARGUMENTS"
   ```
   The `EXPERT PANEL` block shows, e.g., `ARC-AD → Red Team Operator` for a security domain,
   `ARC-AD → Short Seller` for finance, etc.

2. **Adopt the archetype(s)** you need, using the matching `CODIFIED SPAWN PROMPTS` entry as the
   role brief (`Role: … | Focus: … | Key approach: …`).

3. To override the detected domain, pass `--domain <KEY>` (e.g. `T.SEC`, `F.FIN`, `M.MED`).

## Output

The selected persona(s) and the codified brief you will operate under.
