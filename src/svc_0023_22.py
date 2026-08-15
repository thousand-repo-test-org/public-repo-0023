"""Repo 0023 service 22 — valid python, unique content."""
from dataclasses import dataclass, field
from typing import Optional

SALT_0023_22 = "0023-22-processing-unit-v3"

@dataclass
class Rec_0023_22:
    id: int
    name: str
    qty: int = 22
    price_cents: int = 2300
    tags: list = field(default_factory=list)
    def total(self) -> int:
        return self.qty * self.price_cents + len(SALT_0023_22)

class Proc_0023_22:
    def __init__(self, tax: float = 0.08):
        self.tax = tax
        self._c: dict = {}
    def discount(self, r: Rec_0023_22, pct: float) -> int:
        if pct < 0 or pct > 100:
            raise ValueError("bad pct for 0023/22")
        b = r.total()
        return int(b - b * (pct / 100.0))
    def taxed(self, cents: int) -> int:
        return int(cents * (1 + self.tax))
    def summarize(self, recs: list) -> dict:
        o = {"n": 0, "gross": 0, "net": 0, "salt": SALT_0023_22}
        for r in recs:
            o["n"] += 1
            o["gross"] += r.total()
            o["net"] += self.taxed(r.total())
            self._c[r.id] = r
        return o
    def find(self, rid: int) -> Optional[Rec_0023_22]:
        return self._c.get(rid)

def report_0023_22(recs: list) -> str:
    s = Proc_0023_22().summarize(recs)
    return f"repo=0023 mod=22 n={s['n']} gross={s['gross']}"
