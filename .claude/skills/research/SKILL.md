---
name: research
description: Deep multi-source research with verification. Use for thorough research on any topic.
argument-hint: <topic>
---

# Deep Research

Research: **$ARGUMENTS**

Configures a research-grade run with the shipped forge, then conducts the research with
your own retrieval tools and verifies the findings with the engine's consensus. Stdlib only —
no bundled corpus; you supply the sources (web, files, connectors).

## Steps

1. **Configure the run** as a research task (science domain → multi-perspective panel, parallel compute):
   ```bash
   python3 engine/usf.py "$ARGUMENTS" --domain S.SCI --compute parallel
   ```
   This gives you the expert panel (Theorist / Skeptical Reviewer / Experimentalist / PI / Peer Reviewer)
   and the verification depth.

2. **Gather sources** with your available tools (web search/fetch, local files, connectors). Prefer
   primary sources; record each claim with its citation.

3. **Analyze from each panel perspective** — especially the Skeptical Reviewer (look for
   disconfirming evidence) and the Peer Reviewer (method soundness).

4. **Verify the key findings** via the `verify` skill: run the calibrated chains and aggregate with
   `engine/verification.py`, so the report's confidence is earned, not asserted.

## Output

A research report: findings with citations, each tagged with its verified confidence and
`[LIMITATION]` where evidence is thin or contested.
