"""
Reflexion memory — cross-session learning store for the self-evolution loop.

Ported (as a clean stdlib SQLite store) from the usf-7/usf-infrastructure
reflexion.py + learning_daemon concepts that v3's first cut left dormant. This is
what turns oracle_meta's validation gates from `return True` stubs into decisions
informed by what actually happened to prior, similar proposals.

Records every proposal outcome (success / failure / rollback) with a quality
score and keyword fingerprint; retrieves similar prior cases; reports per-module
track record. The improvement loop consults it (anchor + regression gates) and
writes back to it (closing the learning loop).
"""

import _bootpath  # noqa: F401

import re
import sqlite3


class ReflexionStore:
    def __init__(self, path: str = ":memory:"):
        self.db = sqlite3.connect(path)
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS cases(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                module TEXT, category TEXT, risk TEXT, keywords TEXT,
                outcome TEXT, quality REAL, stamp TEXT);
            CREATE INDEX IF NOT EXISTS idx_mod ON cases(module);
        """)
        self.db.commit()

    @staticmethod
    def _kw(text: str) -> str:
        return " ".join(sorted(set(re.findall(r"[a-z]{4,}", (text or "").lower()))))[:400]

    def record(self, module: str, category: str, risk: str, description: str,
               outcome: str, quality: float, stamp: str) -> None:
        self.db.execute(
            "INSERT INTO cases(module,category,risk,keywords,outcome,quality,stamp)"
            " VALUES(?,?,?,?,?,?,?)",
            (module, category, risk, self._kw(description), outcome, quality, stamp))
        self.db.commit()

    def module_stats(self, module: str) -> tuple[int, float | None, float | None]:
        rows = self.db.execute("SELECT outcome, quality FROM cases WHERE module=?",
                               (module,)).fetchall()
        n = len(rows)
        if not n:
            return (0, None, None)
        succ = sum(1 for o, _ in rows if o == "success") / n
        quals = [q for _, q in rows if q is not None]
        return (n, succ, (sum(quals) / len(quals)) if quals else None)

    def prior_failure(self, module: str, category: str) -> bool:
        return self.db.execute(
            "SELECT 1 FROM cases WHERE module=? AND category=? AND "
            "outcome IN ('rollback','failure') LIMIT 1", (module, category)).fetchone() is not None

    def retrieve(self, module: str, description: str, limit: int = 3) -> list[dict]:
        kws = set(self._kw(description).split())
        scored = []
        for cid, cat, kw, oc, q in self.db.execute(
                "SELECT id,category,keywords,outcome,quality FROM cases WHERE module=? "
                "ORDER BY id DESC LIMIT 50", (module,)):
            overlap = len(kws & set(kw.split()))
            scored.append((overlap, {"id": cid, "category": cat, "outcome": oc, "quality": q}))
        scored.sort(key=lambda x: -x[0])
        return [c for _, c in scored[:limit]]


if __name__ == "__main__":
    s = ReflexionStore()
    s.record("plan.planner", "PRECISION", "LOW", "retune panel size", "success", 0.9, "t1")
    s.record("verify.chains", "VERIFICATION", "HIGH", "loosen quorum", "rollback", 0.3, "t2")
    s.record("verify.chains", "VERIFICATION", "HIGH", "loosen quorum again", "failure", 0.2, "t3")
    print("plan.planner stats:", s.module_stats("plan.planner"))
    print("verify.chains stats:", s.module_stats("verify.chains"))
    print("verify.chains prior failure (VERIFICATION)?", s.prior_failure("verify.chains", "VERIFICATION"))
    print("retrieve similar to 'loosen quorum':", s.retrieve("verify.chains", "loosen quorum threshold"))
