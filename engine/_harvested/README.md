# `_harvested/` — reference implementations (NOT on the wired path)

These modules were harvested from prior USF versions (6.9 / 7.0) during the 8.0
consolidation. They are preserved for **provenance and future wiring** — none of
them is imported by the active product, and some do not import standalone (they
were package-internal in their origin tree, e.g. `efficiency/integration.py` and
`agents/spawner.py`, which expected an `omega`/`retrieval` package that is out of
scope here).

**Do not import from `_harvested/` directly.** Honest status per capability (a
full audit found earlier versions of this table overstated what was "replaced"):

| Harvested here | Live-path status |
|---|---|
| `efficiency/*` (tiered_loader, deduplication, token_counter, context_budget) | **Partially reimplemented** by `engine/codex.py` (stdlib tiering + dedup + token budget). codex is **simpler** — it lacks real tiktoken counting, cross-session SQLite dedup, and the categorized budget circuit-breaker. These depth features remain only here. |
| `evolution/sona_router` (Q-learning routing) | **Dormant — no live equivalent.** Re-wiring tracked. |
| `evolution/consensus` (Byzantine f<n/3 voting) | **Being wired** into `engine/verification.py`. |
| `evolution/{learning_daemon, continuity_ledger}` | **Dormant** — `engine/evolution/oracle_meta.py` is governance/flow, NOT a learning/memory store. Re-wiring tracked (gives oracle_meta a real memory + session persistence). |
| `evolution/{circuit_breaker, task_claims, skill_extractor, tldr_analyzer}` | **Dormant.** Not reimplemented. |
| `agents/{spawner, domain_detector}` | Superseded for the live path by `engine/usf.py` (registry loader `select_agents` + regex domain detect) + `engine/calibrator.py`. The richer RAG-injecting spawner + multi-signal detector are **not** reimplemented. |

Nothing here was *degraded* — the copies are byte-faithful to their usf-7 origins.
What's dormant is dormant; this table no longer claims otherwise. Re-wiring any of
these is a capability-scope change and goes through the self-evolution gate
(see `SPEC/VAMPIRIZE-PROTOCOL.md`). Status reflects the remediation roadmap in
`SPEC/AUDIT.md`.
