from __future__ import annotations

import logging
from pathlib import Path


def setup_logging(log_dir: Path | None) -> None:
    log = logging.getLogger()
    log.setLevel(logging.INFO)

    fmt = logging.Formatter("%(asctime)s %(levelname)s %(name)s - %(message)s")

    sh = logging.StreamHandler()
    sh.setFormatter(fmt)
    log.addHandler(sh)

    if log_dir:
        log_dir.mkdir(parents=True, exist_ok=True)
        fh = logging.FileHandler(log_dir / "hub.log")
        fh.setFormatter(fmt)
        log.addHandler(fh)

