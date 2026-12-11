#!/usr/bin/env python3
"""Build the two AI with judgment tools (EN) from their handwritten HTML templates.

WISE-AI           the AI scale for teachers (the English RÄTT-AI)
AI Maturity Map   the maturity matrix for district and school leaders
                  (the English AI-mognadskartan)

Both are one A4 landscape page, for Skool members, so the PDFs live in the
hidden folder. The Swedish originals are in ~/Projekt/Choosewise/workshops/.

Usage:
    /usr/bin/python3 exports/build-ai-with-judgment-pdf.py
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent.parent
jobs = [
    (root / "_unpublished/exports/wise-ai-a4-en.html",
     root / "_unpublished/assets/pdfs/ai-with-judgment/wise-ai-en.pdf"),
    (root / "_unpublished/exports/ai-maturity-map-a4-en.html",
     root / "_unpublished/assets/pdfs/ai-with-judgment/ai-maturity-map-en.pdf"),
]

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    for src, dst in jobs:
        print(f"Building {dst.name} from {src.name}")
        page.goto(src.as_uri(), wait_until="networkidle")
        page.emulate_media(media="print")
        dst.parent.mkdir(parents=True, exist_ok=True)
        # Sidstorleken (A4 liggande) kommer ur mallens @page, därav prefer_css_page_size.
        page.pdf(
            path=str(dst),
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
            prefer_css_page_size=True,
        )
        print(f"  → {dst.stat().st_size // 1024} KB")
    browser.close()
print("Done.")
