---
name: learn
description: Cross-session learning and technique recommendations. Use to record successes or get recommendations based on history.
argument-hint: [record|recommend] <details>
---

# Learning System

Action: **$ARGUMENTS**

Backed by the shipped reflexion memory store (`engine/evolution/memory.py`) — a stdlib
SQLite case base of what worked and what rolled back, the same store the self-evolution
loop consults. Persist it across sessions by pointing it at a durable file (`~/.usf/reflexion.db`).

## Record an outcome

```bash
python3 -c "import sys, os, time; sys.path.insert(0,'engine/evolution'); \
os.makedirs(os.path.expanduser('~/.usf'), exist_ok=True); \
from memory import ReflexionStore; \
s = ReflexionStore(os.path.expanduser('~/.usf/reflexion.db')); \
s.record('<module-or-target>', '<category>', 'LOW', '<what you tried>', 'success', 0.9, time.strftime('%Y%m%d%H%M%S')); \
print('recorded')"
```
Use outcome `success` (quality ~0.9) or `failure`/`rollback` (quality ~0.3).

## Get recommendations / track record

```bash
python3 -c "import sys, os; sys.path.insert(0,'engine/evolution'); \
from memory import ReflexionStore; \
s = ReflexionStore(os.path.expanduser('~/.usf/reflexion.db')); \
print('track record:', s.module_stats('<module-or-target>')); \
print('similar prior cases:', s.retrieve('<module-or-target>', '<what you are about to try>'))"
```

## Output

For `record`: confirmation. For `recommend`: the per-target track record `(n, success_rate, avg_quality)`
and the most similar prior cases, ranked by keyword overlap — so repeated rolled-back ideas are visible.
