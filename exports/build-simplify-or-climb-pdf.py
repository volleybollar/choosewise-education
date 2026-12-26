#!/usr/bin/env python3
"""Build the one-page guide "Simplify or climb?" (EN, A4) from its HTML source.

Usage:
    /usr/bin/python3 exports/build-simplify-or-climb-pdf.py
"""
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "_unpublished/exports/simplify-or-climb-a4-en.html"
DST = ROOT / "assets/pdfs/free/simplify-or-climb-en.pdf"

with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(SRC.as_uri(), wait_until="networkidle")
    page.pdf(path=str(DST), format="A4", print_background=True, prefer_css_page_size=True,
             margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
    browser.close()
print(f"Built {DST.relative_to(ROOT)} from {SRC.relative_to(ROOT)}")
