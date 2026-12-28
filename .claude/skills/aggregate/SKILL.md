---
name: aggregate
description: Combine outputs from multiple agents or searches into unified results. Use after parallel operations.
argument-hint: <what-to-aggregate>
---

# Result Aggregation

Combine and synthesize: **$ARGUMENTS**

Aggregation in USF is not ad-hoc: the compute topology names the method, and for
verdict-style agreement the shipped `engine/verification.py` consensus is the aggregator. Stdlib only.

## Steps

1. **Find the right aggregation method** for this work — the planner names it:
   ```bash
   python3 engine/usf.py "$ARGUMENTS" --json
   ```
   Read `aggregation` (e.g. `confidence_weighted_average`, `majority_vote`, `best_of_n`,
   `weighted_combination`) — that is how the parallel outputs should be combined.

2. **De-duplicate** overlapping content first with the efficiency layer (see the `efficiency` skill:
   `codex.assemble_context` drops hash-duplicate chunks and tiers by relevance).

3. **Aggregate:**
   - For *factual verdicts* (agree/disagree + confidence), feed each source as a `ChainVote` into
     `engine/verification.py` (see the `verify` skill) — you get a consensus verdict, a capped
     confidence, independence discounts, and explicit dissent.
   - For *free-form outputs*, combine per the plan's `aggregation` method, ranking by relevance/severity
     and surfacing consensus vs. disagreement.

## Output

A single synthesized result: ranked findings, the consensus, confidence, and any dissenting views.
