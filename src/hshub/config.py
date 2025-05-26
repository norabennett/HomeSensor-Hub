from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class HubConfig:
    data_dir: Path
    host: str = "127.0.0.1"
    port: int = 8787

    @staticmethod
    def default(base: Path | None = None) -> "HubConfig":
        base = base or Path.cwd()
        data_dir = base / ".data"
        return HubConfig(data_dir=data_dir)

