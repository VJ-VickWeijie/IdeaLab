"""Loopback-only HTTP mock for synthetic, read-only item lookup.

This file is a teaching draft and has not been executed. It is not an
authentication service, production API, SAP client, or general file server.
"""

from __future__ import annotations

import hmac
import json
import os
import re
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit


HOST = "127.0.0.1"
PORT = 8765
TOKEN = os.environ.get("AM02_FAKE_TOKEN", "")
ITEM_PATTERN = re.compile(r"^/v1/items/(SYN-ITEM-[0-9]{3})$")
FIXTURE = Path(__file__).resolve().parents[1] / "fixtures" / "items.json"


def load_items() -> dict[str, dict[str, object]]:
    with FIXTURE.open("r", encoding="utf-8") as stream:
        parsed = json.load(stream)
    return {item["id"]: item for item in parsed["items"]}


class Handler(BaseHTTPRequestHandler):
    server_version = "AM02SyntheticMock/1.0"
    items = load_items()

    def respond(self, status: int, payload: dict[str, object]) -> None:
        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if not TOKEN:
            self.respond(503, {"error": "training token is not configured"})
            return

        supplied = self.headers.get("Authorization", "")
        expected = f"Bearer {TOKEN}"
        if not hmac.compare_digest(supplied, expected):
            self.respond(401, {"error": "unauthorized"})
            return

        path = urlsplit(self.path).path
        match = ITEM_PATTERN.fullmatch(path)
        if match is None:
            self.respond(400, {"error": "invalid synthetic item path"})
            return

        item = self.items.get(match.group(1))
        if item is None:
            self.respond(404, {"error": "synthetic item not found"})
            return
        self.respond(200, {"item": item})

    def do_POST(self) -> None:
        self.respond(405, {"error": "method not allowed"})

    do_PUT = do_POST
    do_PATCH = do_POST
    do_DELETE = do_POST

    def log_message(self, format: str, *args: object) -> None:
        # Do not log request headers or token values.
        print(f"{self.address_string()} - {format % args}")


def main() -> None:
    if not TOKEN or TOKEN == "training-only-not-a-secret":
        print("Set AM02_FAKE_TOKEN to a different training-only placeholder first.")
        raise SystemExit(2)

    server = ThreadingHTTPServer((HOST, PORT), Handler)
    print(f"Synthetic read-only mock listening on http://{HOST}:{PORT}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        server.server_close()
        print("Mock stopped.")


if __name__ == "__main__":
    main()
