from __future__ import annotations

import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse
from pathlib import Path
from typing import Any

from .config import HubConfig
from .logging import setup_logging
from .storage import JSONLStore, Reading


class HubHandler(BaseHTTPRequestHandler):
    store: JSONLStore

    def _send(self, code: int, body: Any, ctype: str = "application/json") -> None:
        raw = body if isinstance(body, (bytes, bytearray)) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(raw)))
        self.end_headers()
        self.wfile.write(raw)

    def do_GET(self) -> None:  # noqa: N802
        p = urlparse(self.path)
        if p.path == "/healthz":
            self._send(200, {"ok": True})
            return
        if p.path == "/tail":
            self._send(200, HubHandler.store.tail(50))
            return
        if p.path == "/":
            # serve static web page from web/
            root = Path(__file__).resolve().parent.parent.parent / "web" / "index.html"
            if root.exists():
                raw = root.read_bytes()
                self._send(200, raw, ctype="text/html; charset=utf-8")
                return
        self._send(404, {"error": "not found"})

    def do_POST(self) -> None:  # noqa: N802
        if self.path != "/ingest":
            self._send(404, {"error": "not found"})
            return
        length = int(self.headers.get("Content-Length", "0"))
        payload = self.rfile.read(length)
        try:
            data = json.loads(payload)
            if isinstance(data, dict):
                data = [data]
            readings = [Reading(**d) for d in data]
            HubHandler.store.append(readings)
            self._send(200, {"ok": True, "count": len(readings)})
        except Exception as e:  # noqa: BLE001
            self._send(400, {"error": str(e)})


def run(config: HubConfig | None = None) -> None:
    config = config or HubConfig.default(Path.cwd())
    setup_logging(config.data_dir / "logs")
    store = JSONLStore(config.data_dir)
    HubHandler.store = store

    server = HTTPServer((config.host, config.port), HubHandler)
    try:
        server.serve_forever()
    finally:
        server.server_close()


if __name__ == "__main__":
    run()
