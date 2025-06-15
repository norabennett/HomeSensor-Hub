from __future__ import annotations

import csv
from pathlib import Path
from hshub.storage import JSONLStore


def export_csv(out: Path) -> None:
    store = JSONLStore(Path(".data"))
    rows = store.tail(10_000)
    with out.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["ts", "sensor", "kind", "value"]) 
        w.writeheader()
        for r in rows:
            w.writerow({k: r.get(k) for k in w.fieldnames})


if __name__ == "__main__":
    export_csv(Path("export.csv"))

