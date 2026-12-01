#!/usr/bin/env python3
"""Serve dist/ at http://127.0.0.1:8765/dow4-guides/ for local checks."""

from __future__ import annotations

import argparse
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "dist"
PREFIX = "/dow4-guides"


class Handler(SimpleHTTPRequestHandler):
    def translate_path(self, path: str) -> str:
        clean = path.split("?", 1)[0].split("#", 1)[0]
        if clean == PREFIX or clean.startswith(PREFIX + "/"):
            rel = clean[len(PREFIX) :].lstrip("/")
        else:
            rel = ""
        target = (ROOT / rel).resolve()
        root = ROOT.resolve()
        if root not in target.parents and target != root:
            return str(root / "404.html")
        return str(target)

    def log_message(self, fmt: str, *args) -> None:
        print("%s - %s" % (self.address_string(), fmt % args))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), partial(Handler, directory=str(ROOT)))
    print(f"Serving {ROOT} at http://127.0.0.1:{args.port}{PREFIX}/")
    server.serve_forever()


if __name__ == "__main__":
    main()
