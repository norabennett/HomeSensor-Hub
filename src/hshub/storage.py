from __future__ import annotations

import json
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Iterable


@dataclass
class Reading:
    sensor: str
    kind: str  # e.g. "temp", "hum", "co2", "motion"
    value: float | int | bool
    ts: str | None = None  # ISO8601

    def normalized(self) -> "Reading":
        if not self.ts:
            self.ts = datetime.now(timezone.utc).isoformat()
        return self


class JSONLStore:
    def __init__(self, base: Path):
        self.base = base
        self.base.mkdir(parents=True, exist_ok=True)
        self.file = self.base / "readings.jsonl"

    def append(self, items: Iterable[Reading]) -> None:
        self.base.mkdir(parents=True, exist_ok=True)
        with self.file.open("a", encoding="utf-8") as f:
            for r in items:
                r = r.normalized()
                f.write(json.dumps(asdict(r), ensure_ascii=False) + "\n")

    def tail(self, n: int = 50) -> list[dict]:
        if not self.file.exists():
            return []
        with self.file.open("r", encoding="utf-8") as f:
            lines = f.readlines()[-n:]
            return [json.loads(x) for x in lines]

