"""Vakter för bildkatalogen över de 140 infografikstilarna.

PDF:en (assets/pdfs/nlm-140-prompts-en.pdf, 26 sidor) visar en bild av varje
stil i stället för prompttexten. Varje bild länkar till sin stil på
stilsidan, där prompten kopieras med ett klick. Sida 2 förklarar att
läraren själv ger AI:n innehållet och har samma två mallar som rutan
"How to use a style" på sajten. Källa och PDF byggs av
exports/build-infographic-styles-catalog-pdf.py ur sajtens egna filer.

Sist i filen: länken till en enskild stil (/infographic-styles/#style-12)
i en riktig webbläsare, eftersom korten ritas av JavaScript.
Spec: docs/superpowers/specs/2026-12-21-infographic-styles-catalog-design.md.
"""
import functools
import html
import http.server
import importlib.util
import json
import re
import socketserver
import threading
from pathlib import Path

import pytest
from pypdf import PdfReader

ROOT = Path(__file__).resolve().parents[2]
PDF = ROOT / "assets/pdfs/nlm-140-prompts-en.pdf"
SRC = ROOT / "_unpublished/exports/infographic-styles-catalog-a4-en.html"
BUILD = ROOT / "exports/build-infographic-styles-catalog-pdf.py"
DATA = ROOT / "infographic-styles/styles-en.json"
LINK = "https://choosewise.education/infographic-styles/#"
PER_PAGE = 6


def builder():
    spec = importlib.util.spec_from_file_location("catalog_builder", BUILD)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def styles():
    return json.loads(DATA.read_text(encoding="utf-8"))


def squeeze(text):
    # pypdf delar ibland ord och CSS-versaler kommer ut som versaler, så
    # jämförelserna görs utan blanksteg och skiftlägesokänsligt.
    return re.sub(r"\s+", "", text).lower()


@functools.lru_cache(maxsize=None)
def pages():
    return [squeeze(p.extract_text()) for p in PdfReader(PDF).pages]


def links(page):
    out = []
    for annot in page.get("/Annots") or []:
        uri = annot.get_object().get("/A", {}).get("/URI")
        if uri:
            out.append(uri)
    return out


# ── PDF:en ──────────────────────────────────────────────────────────────

def test_twenty_six_pages():
    """Omslag, instruktionssida och 24 katalogsidor (140 stilar, sex per sida)."""
    assert len(PdfReader(PDF).pages) == 26


def test_every_style_is_on_its_page_with_its_link():
    """Varje stil står på rätt sida med sin rad från sajten, och bilden
    länkar till just den stilen på stilsidan."""
    reader = PdfReader(PDF)
    for i, style in enumerate(styles()):
        page_no = 2 + i // PER_PAGE
        assert squeeze(style["description"]) in pages()[page_no], style["id"]
        assert LINK + style["id"] in links(reader.pages[page_no]), style["id"]


def test_one_link_per_style_and_no_others():
    reader = PdfReader(PDF)
    found = sorted(uri for page in reader.pages for uri in links(page))
    assert found == sorted(LINK + s["id"] for s in styles())


def test_prompts_are_not_printed():
    """Det som gjordes om: ingen prompttext i PDF:en. Prompten kopieras på
    sajten, ingen skriver av den för hand."""
    whole = "".join(pages())
    for style in styles():
        assert squeeze(style["prompt"][:80]) not in whole, style["id"]


def test_how_to_page_says_the_content_is_the_readers_own():
    how_to = pages()[1]
    for sentence in (
        "How to use a style",
        "It says nothing about your topic.",
        "The content always comes from you.",
        "Copy its prompt",
        "choosewise.education/infographic-styles",
    ):
        assert squeeze(sentence) in how_to, sentence


def test_how_to_page_carries_the_age_limits():
    """Johans regel för allt AI-innehåll: åldersgränserna står alltid med."""
    how_to = pages()[1]
    assert squeeze("only available to users aged 18 and over") in how_to
    assert squeeze("ChatGPT is for users aged 13 and over") in how_to


def test_templates_match_the_website():
    """Mallarna i PDF:en är sajtens mallar, ord för ord. Bara stilluckan i
    slutet har en egen text, eftersom PDF:en inte har prompterna på sidan."""
    b = builder()
    web = b.web_templates()
    assert len(web) == 2
    for template in web:
        assert squeeze(b.pdf_template(template)) in pages()[1]
        assert "from this page" not in b.pdf_template(template)


def test_light_enough_to_download():
    """Pekar bygget direkt på sajtens webp-bilder blir PDF:en flera gånger
    större (Chrome bäddar in dem omkodade). Med JPEG-kopior är den cirka 9 MB."""
    assert PDF.stat().st_size < 12_000_000


# ── Källan ──────────────────────────────────────────────────────────────

def test_source_is_what_the_builder_writes():
    """Källfilen är byggarens utdata. Ändras sajtens stilfil eller mallarna
    utan att PDF:en byggs om blir det här testet rött."""
    assert SRC.read_text(encoding="utf-8") == builder().render_catalog_html(styles())


def test_source_shows_the_websites_own_pictures():
    """Källan pekar på sajtens bilder, så att den går att öppna i en
    webbläsare. Varje bild som den pekar på finns."""
    source = SRC.read_text(encoding="utf-8")
    images = [html.unescape(src) for src in re.findall(r'<img src="([^"]+)"', source)]
    assert len(images) == 2 * len(styles())  # mosaiken på omslaget och katalogen
    for src in images:
        assert (SRC.parent / src).resolve().is_file(), src


# ── Länken till en enskild stil, i en riktig webbläsare ─────────────────

@pytest.fixture(scope="module")
def site():
    class Quiet(http.server.SimpleHTTPRequestHandler):
        def log_message(self, *args):
            pass

    class Server(socketserver.TCPServer):
        allow_reuse_address = True

    srv = Server(("127.0.0.1", 0), functools.partial(Quiet, directory=str(ROOT)))
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    yield f"http://127.0.0.1:{srv.server_address[1]}"
    srv.shutdown()


@pytest.fixture(scope="module")
def browser():
    pw = pytest.importorskip("playwright.sync_api").sync_playwright().start()
    b = pw.chromium.launch()
    yield b
    b.close()
    pw.stop()


IN_VIEW = """id => {
  const r = document.getElementById(id).getBoundingClientRect();
  return r.top >= 0 && r.bottom <= window.innerHeight;
}"""


def wait_until_in_view(page, card_id):
    """Väntar tills kortet syns helt; annars blir testet rött efter fem
    sekunder. Hoppet till kortet är direkt med flit: ett mjukt hopp avbröts
    ibland nära sidans topp när ScrollTrigger mätte sidan (se
    openLinkedCard i render-grid.js)."""
    page.wait_for_function(IN_VIEW, arg=card_id, timeout=5000)


@pytest.mark.parametrize("path", ["/infographic-styles/", "/sv/infografik-stilar/"])
def test_link_opens_that_style(site, browser, path):
    """PDF:ens länk hoppar till rätt kort och vänder det, så att prompten
    och kopieringsknappen syns. Inget annat kort vänds."""
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(f"{site}{path}#style-116", wait_until="networkidle")
    page.wait_for_selector("#style-116.is-flipped")
    wait_until_in_view(page, "style-116")
    assert page.locator(".flipcard.is-flipped").count() == 1
    assert "116" in page.locator("#style-116 .copy-btn").inner_text()
    page.close()


def test_no_link_no_card_turned(site, browser):
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(f"{site}/infographic-styles/", wait_until="networkidle")
    page.wait_for_selector(".flipcard")
    assert page.locator(".flipcard").count() == len(styles())
    assert page.locator(".flipcard.is-flipped").count() == 0
    assert page.evaluate("window.scrollY") == 0
    page.close()


def test_a_new_link_on_the_open_page_turns_the_new_card(site, browser):
    """Den som klickar på en bild till i PDF:en, med sidan redan öppen."""
    page = browser.new_page(viewport={"width": 1280, "height": 900})
    page.goto(f"{site}/infographic-styles/#style-3", wait_until="networkidle")
    page.wait_for_selector("#style-3.is-flipped")
    page.evaluate("location.hash = '#style-90'")
    page.wait_for_selector("#style-90.is-flipped")
    wait_until_in_view(page, "style-90")
    page.close()
