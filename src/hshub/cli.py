from __future__ import annotations

import argparse
from pathlib import Path

from .app import run
from .config import HubConfig


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="hshub", description="HomeSensor Hub")
    p.add_argument("cmd", choices=["serve"], help="command to run")
    p.add_argument("--data-dir", default=None)
    p.add_argument("--host", default=None)
    p.add_argument("--port", default=None)
    args = p.parse_args(argv)

    if args.cmd == "serve":
        cfg = HubConfig.default(Path.cwd())
        if args.data_dir:
            cfg = HubConfig(data_dir=Path(args.data_dir), host=cfg.host, port=cfg.port)
        if args.host:
            cfg = HubConfig(data_dir=cfg.data_dir, host=args.host, port=cfg.port)
        if args.port:
            cfg = HubConfig(data_dir=cfg.data_dir, host=cfg.host, port=int(args.port))
        run(cfg)
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())

