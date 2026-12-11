#!/usr/bin/env python3
# scripts/build-skool-library.py
"""Bygger bilderna av resursbiblioteket i Skool ur exports/skool-library.html.

Två steg:
  1. Renderar framsidan på varje guide i bilden ur PDF:erna, så att
     omslagen följer med när en guide uppdateras.
  2. Renderar källfilens tre versioner till PNG.

Rendering kräver en lokal server — file:// ger fallback-typsnitt. Samma
skäl som i build-skool-promo.py.

Kör:  /usr/bin/python3 scripts/build-skool-library.py
"""
from __future__ import annotations

import http.server
import socketserver
import subprocess
import threading
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SKOOL = ROOT / "assets/images/brand/skool"
SOURCE = "exports/skool-library.html"
PORT = 8803

# Visual Codes Vol. 2 och 3 byggs utanför repot, i mappen bredvid. Körs
# skriptet i en worktree (.worktrees/<namn>/) ligger den mappen tre nivåer upp.
_beside = ROOT.parent / "visual-codes-pdf/build"
VISUAL_CODES = _beside if _beside.exists() else ROOT.parents[2] / "visual-codes-pdf/build"

GUIDES = ROOT / "_unpublished/assets/pdfs/guides"
# Omslagets namn i bilden -> PDF:en det renderas ur
COVERS = {
    "wise-framework-en": ROOT / "assets/pdfs/wise/wise-framework-en.pdf",
    "wise-ai-en": ROOT / "_unpublished/assets/pdfs/ai-with-judgment/wise-ai-en.pdf",
    "ai-maturity-map-en": ROOT / "_unpublished/assets/pdfs/ai-with-judgment/ai-maturity-map-en.pdf",
    "apple-intelligence-guide-en": GUIDES / "apple-intelligence-guide-en.pdf",
    "chatgpt-guide-en": GUIDES / "chatgpt-guide-en.pdf",
    "claude-guide-en": ROOT / "assets/pdfs/guides/claude-guide-en.pdf",
    "copilot-guide-en": GUIDES / "copilot-guide-en.pdf",
    "gemini-notebook-guide-en": GUIDES / "gemini-notebook-guide-en.pdf",
    "visual-codes-study-en": ROOT / "assets/pdfs/free/visual-codes-study-en.pdf",
    "text-codes-50-en": VISUAL_CODES / "text-codes-50-en.pdf",
    "visual-codes-50-en": ROOT / "assets/pdfs/free/visual-codes-50-en.pdf",
    "visual-codes-200-en": VISUAL_CODES / "visual-codes-200-en.pdf",
    "nlm-140-prompts-en": ROOT / "assets/pdfs/nlm-140-prompts-en.pdf",
    "prompts-teachers-en": ROOT / "assets/pdfs/prompts/teachers-en.pdf",
    "ai-for-students-en": GUIDES / "ai-for-students-en.pdf",
    "ai-or-human-en": ROOT / "assets/pdfs/free/ai-or-human-en.pdf",
    "presentation-skills-guide-en": ROOT / "assets/pdfs/presentation-skills-guide-en.pdf",
    "build-your-ai-os-en": GUIDES / "build-your-ai-os-en.pdf",
}

# version i källfilen -> (filnamn, bredd, höjd)
VERSIONS = {
    "about": ("resource-library-about", 1920, 1080),
    "feed": ("resource-library-feed", 1080, 1350),
    "wide": ("resource-library-wide", 1200, 630),
}


def build_covers() -> None:
    """Första sidan i varje PDF som PNG, 900 px på längsta sidan."""
    out_dir = SKOOL / "covers"
    out_dir.mkdir(parents=True, exist_ok=True)
    for name, pdf in COVERS.items():
        if not pdf.exists():
            raise SystemExit(f"PDF:en saknas: {pdf}")
        subprocess.run(
            ["pdftoppm", "-f", "1", "-l", "1", "-png", "-singlefile",
             "-scale-to", "900", str(pdf), str(out_dir / name)],
            check=True)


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


def build_images() -> None:
    httpd = serve()
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch()
            for version, (name, width, height) in VERSIONS.items():
                page = browser.new_page(viewport={"width": width, "height": height})
                page.goto(f"http://127.0.0.1:{PORT}/{SOURCE}?v={version}",
                          wait_until="networkidle")
                # Ladda typsnitten uttryckligen och vägra skärmdumpa om något
                # saknas — annars blir bilden tyst satt i ett systemtypsnitt.
                for font in ('600 30px "Hanken Grotesk"', '300 30px "Hanken Grotesk"',
                             'italic 48px "Instrument Serif"'):
                    page.evaluate(f"document.fonts.load('{font}')")
                    if not page.evaluate(f"document.fonts.check('{font}')"):
                        raise RuntimeError(f"Typsnittet laddades inte: {font}")
                # Alla omslag måste ha laddats, annars blir hålen synliga i bilden.
                missing = page.evaluate(
                    "[...document.images].filter(i => i.offsetParent && !i.naturalWidth).map(i => i.src)")
                if missing:
                    raise RuntimeError(f"Omslag laddades inte: {missing}")
                png = SKOOL / f"{name}.png"
                page.screenshot(path=str(png))
                page.close()
                print(f"  {png.relative_to(ROOT)}")
            browser.close()
    finally:
        httpd.shutdown()
        httpd.server_close()


if __name__ == "__main__":
    build_covers()
    build_images()
