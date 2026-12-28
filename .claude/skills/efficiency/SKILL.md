---
name: efficiency
description: Optimize token usage and context loading. Use when working with large datasets or long sessions.
argument-hint: <text-or-file-to-compress>
---

# Context Efficiency

Compress / tier context for: **$ARGUMENTS**

Uses the shipped efficiency layer in `engine/codex.py` — relevance-tiered, deduplicated
context assembly (L1 full / L2 lead-sentences / L3 headers), with a measured reduction ratio.
Stdlib only (uses `tiktoken` for token counts if present, else a char/4 estimate).

## Strategies (what the engine does)

1. **Relevance tiering** — chunks with relevance ≥0.7 kept full, ≥0.4 as lead sentences, else headers.
2. **Deduplication** — exact (normalized) duplicate chunks dropped by hash.
3. **Budget fit** — chunks added by relevance until the token budget is hit; `tldr_best_fit`
   picks the highest summary level that fits.

## Steps

1. **Assemble under a budget** (replace the chunks with your real `(text, relevance)` pairs):
   ```bash
   python3 -c "import sys; sys.path.insert(0,'engine'); \
   from codex import assemble_context; \
   chunks = [('<high-relevance text>', 0.9), ('<low-relevance text>', 0.2)]; \
   text, stats = assemble_context(chunks, budget_tokens=2000); \
   print(stats.raw_tokens, '->', stats.final_tokens, f'({stats.ratio:.2f}x, deduped={stats.deduped})'); \
   print(text)"
   ```

2. **Apply the pattern** to your working context: load summaries first, expand on demand, drop duplicates.

## Output

The assembled context plus the reduction stats (raw → final tokens, ratio, duplicates removed).
