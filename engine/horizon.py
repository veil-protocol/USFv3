"""
Horizon — long-session checkpoint / resume (ENGINE-7), ported from the prose-only
spec. Lets a multi-step, long-horizon run checkpoint its progress and resume from
the last checkpoint after an interruption. SQLite, stdlib.

Distinct from session.py (user run-history) and version_lineage (framework
evolution): horizon is the *in-flight* state of one long task.
"""

from __future__ import annotations

import json
import sqlite3


class Horizon:
    def __init__(self, path: str = ":memory:"):
        self.db = sqlite3.connect(path)
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS checkpoints(
                run TEXT, step INTEGER, name TEXT, state TEXT, stamp TEXT,
                status TEXT)""")
        self.db.commit()

    def checkpoint(self, run: str, name: str, state: dict, stamp: str,
                   status: str = "in_progress") -> int:
        step = len(self.steps(run))
        self.db.execute("INSERT INTO checkpoints VALUES(?,?,?,?,?,?)",
                        (run, step, name, json.dumps(state), stamp, status))
        self.db.commit()
        return step

    def steps(self, run: str) -> list[dict]:
        return [{"step": s, "name": n, "status": st}
                for s, n, st in self.db.execute(
                    "SELECT step, name, status FROM checkpoints WHERE run=? ORDER BY step",
                    (run,))]

    def resume(self, run: str) -> dict | None:
        row = self.db.execute(
            "SELECT step, name, state, status FROM checkpoints WHERE run=? "
            "ORDER BY step DESC LIMIT 1", (run,)).fetchone()
        if not row:
            return None
        return {"step": row[0], "name": row[1], "state": json.loads(row[2]), "status": row[3]}

    def complete(self, run: str, stamp: str) -> None:
        self.checkpoint(run, "DONE", {}, stamp, status="complete")


if __name__ == "__main__":
    h = Horizon()
    h.checkpoint("job1", "DETECT", {"domain": "T.SEC"}, "t1")
    h.checkpoint("job1", "ELABORATE", {"draft": "v1"}, "t2")
    print("steps:", h.steps("job1"))
    r = h.resume("job1")
    print("resume from:", r["name"], "state=", r["state"])
