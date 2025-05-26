from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable


@dataclass
class Rule:
    kind: str
    op: str
    threshold: float

    def check(self, reading: dict) -> bool:
        if reading.get("kind") != self.kind:
            return False
        val = reading.get("value")
        if self.op == ">" and val > self.threshold:
            return True
        if self.op == "<" and val < self.threshold:
            return True
        return False


def evaluate(rules: Iterable[Rule], readings: list[dict]) -> list[tuple[Rule, dict]]:
    hits: list[tuple[Rule, dict]] = []
    for r in rules:
        for rd in readings:
            if r.check(rd):
                hits.append((r, rd))
    return hits

