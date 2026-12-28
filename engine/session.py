"""
Session persistence — cross-session USER state (R6).

Distinct from version_lineage (which tracks the *framework's* self-evolution):
this persists a user's run history per session id, so `--session X` resumes and
appends. Hash-chained for tamper-evidence (ported from the dormant
continuity_ledger concept), SQLite, stdlib.
"""

from __future__ import annotations

import hashlib
import json
import pathlib
import sqlite3


def _default_path() -> str:
    d = pathlib.Path.home() / ".usf"
    d.mkdir(parents=True, exist_ok=True)
    return str(d / "sessions.db")


class SessionStore:
    def __init__(self, path: str | None = None):
        self.db = sqlite3.connect(path or _default_path())
        self.db.execute("""
            CREATE TABLE IF NOT EXISTS runs(
                session TEXT, seq INTEGER, vision TEXT, plan TEXT,
                prev_hash TEXT, hash TEXT, stamp TEXT)""")
        self.db.commit()

    @staticmethod
    def _hash(prev: str, payload: str) -> str:
        return hashlib.sha256((prev + payload).encode()).hexdigest()[:16]

    def history(self, session: str) -> list[dict]:
        return [{"seq": s, "vision": v, "hash": h, "stamp": st}
                for s, v, h, st in self.db.execute(
                    "SELECT seq, vision, hash, stamp FROM runs WHERE session=? ORDER BY seq",
                    (session,))]

    def append(self, session: str, vision: str, plan: dict, stamp: str) -> dict:
        hist = self.history(session)
        seq = len(hist)
        prev = hist[-1]["hash"] if hist else "genesis"
        payload = json.dumps({"vision": vision, "plan": plan}, sort_keys=True)
        h = self._hash(prev, payload)
        self.db.execute("INSERT INTO runs VALUES(?,?,?,?,?,?,?)",
                        (session, seq, vision, json.dumps(plan), prev, h, stamp))
        self.db.commit()
        return {"seq": seq, "prior": len(hist), "hash": h}

    def verify_chain(self, session: str) -> bool:
        prev = "genesis"
        for v, plan, ph, h in self.db.execute(
                "SELECT vision, plan, prev_hash, hash FROM runs WHERE session=? ORDER BY seq",
                (session,)):
            payload = json.dumps({"vision": v, "plan": json.loads(plan)}, sort_keys=True)
            if ph != prev or self._hash(prev, payload) != h:
                return False
            prev = h
        return True


if __name__ == "__main__":
    s = SessionStore(":memory:")
    s.append("demo", "audit the auth service", {"pl": 4}, "t1")
    r = s.append("demo", "now harden the session tokens", {"pl": 4}, "t2")
    print("appended:", r)
    print("history:", [(h["seq"], h["vision"]) for h in s.history("demo")])
    print("chain intact:", s.verify_chain("demo"))
