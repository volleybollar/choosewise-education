#!/usr/bin/env python3
# scripts/build-skool-lens.py
"""Bygger linsbilden till About i Skool ur exports/skool-lens-1920x1080.html.

Bilden visar att allt i communityt ses genom teaching and learning:
ett förstoringsglas över ett moln av ämnen.

Rendering kräver en lokal server — file:// ger fallback-typsnitt. Samma
skäl som i build-skool-promo.py.

Kör:  /usr/bin/python3 scripts/build-skool-lens.py
"""
from __future__ import annotations

import http.server
import socketserver
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SOURCE = "exports/skool-lens-1920x1080.html"
OUT = ROOT / "assets/images/brand/skool/lens-about.png"
PORT = 8804


class _Server(socketserver.TCPServer):
    # Annars är porten upptagen en stund efter en avbruten körning
    allow_reuse_address = True


def serve() -> socketserver.TCPServer:
    handler = lambda *a, **kw: http.server.SimpleHTTPRequestHandler(
        *a, directory=str(ROOT), **kw)
    try:
        httpd = _Server(("127.0.0.1", PORT), handler)
    except OSError as exc:
        raise SystemExit(
            f"Kunde inte binda 127.0.0.1:{PORT} ({exc}). Troligen en kvarglömd "
            f"server — kör `lsof -i :{PORT}`, avsluta processen, eller ändra PORT.")
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    return httpd


def build() -> None:
    httpd = serve()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            page = browser.new_page(viewport={"width": 1920, "height": 1080})
            page.goto(f"http://127.0.0.1:{PORT}/{SOURCE}", wait_until="networkidle")
            # Ladda typsnitten uttryckligen och vägra skärmdumpa om något
            # saknas — annars blir bilden tyst satt i ett systemtypsnitt.
            for font in ('600 84px "Hanken Grotesk"', 'italic 48px "Instrument Serif"'):
                page.evaluate(f"document.fonts.load('{font}')")
                if not page.evaluate(f"document.fonts.check('{font}')"):
                    raise RuntimeError(f"Typsnittet laddades inte: {font}")
            page.screenshot(path=str(OUT))
            print(f"  {OUT.relative_to(ROOT)}")
            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()


if __name__ == "__main__":
    build()
