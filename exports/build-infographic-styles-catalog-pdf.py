#!/usr/bin/env python3
"""Bygger bildkatalogen över de 140 infografikstilarna (A4, 26 sidor).

Sida 1      omslag med en mosaik av alla 140 stilar
Sida 2      "How to use a style": tre steg, de två mallarna från stilsidan,
            inställningarna i Gemini Notebook och åldersgränserna
Sida 3–26   sex stilar per sida: bild, nummer och raden om vad stilen passar
            till. Varje bild är en länk till sin stil på stilsidan, där
            prompten kopieras med ett klick. Sista sidan har två stilar, en
            avslutande ruta och licensen.

Katalogen ersätter den gamla PDF:en med 67 sidor prompttext. Prompterna står
inte i PDF:en: ingen skriver av dem för hand, de kopieras på sajten.

Allt innehåll kommer från sajten, så katalogen följer med när sajten ändras:
  - stilarna (nummer, rad, bild) ur infographic-styles/styles-en.json
  - de två mallarna ur rutan "How to use a style" i infographic-styles/index.html

Skriver HTML-källan till _unpublished/exports/infographic-styles-catalog-a4-en.html
(så att PDF:en alltid har en redigerbar källa) och PDF:en till
assets/pdfs/nlm-140-prompts-en.pdf. Filnamnet är kvar från den gamla PDF:en,
så att länkar, nedladdningsräknaren och Skool-biblioteket fungerar som förut.

Användning:
    /usr/bin/python3 exports/build-infographic-styles-catalog-pdf.py
"""
from __future__ import annotations

import html
import json
import re
import tempfile
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "infographic-styles/styles-en.json"
WEB_PAGE = ROOT / "infographic-styles/index.html"
SRC = ROOT / "_unpublished/exports/infographic-styles-catalog-a4-en.html"
DST = ROOT / "assets/pdfs/nlm-140-prompts-en.pdf"

TITLE = "140 visual styles for infographics"
URL = "choosewise.education/infographic-styles"
LINK = "https://choosewise.education/infographic-styles/"
DATE = "December 2026"
PER_PAGE = 6          # två spalter, tre rader
NUM_WIDTH_MM = {1: 4, 2: 7.2, 3: 10.5}   # antal siffror -> numrets bredd
# Mallarna på sajten slutar med "[paste a style prompt from this page]".
# I PDF:en finns inga prompter på sidan, så luckan får en egen text.
WEB_SLOT = "[paste a style prompt from this page]"
PDF_SLOT = "[paste the style prompt you copied]"

# Katalogens utseende. Färger och typsnitt kommer från den delade
# exports/_guide-print.css (Blueprint: blått, koppar, Hanken Grotesk 300–500).
STYLE = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; margin: 0; padding: 0; }
html, body { background: var(--color-bg); }
body { font-family: var(--font-body); color: var(--color-text-soft); font-size: 10pt; line-height: 1.45; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
strong, b { font-weight: 500; color: var(--color-text); }
a { color: inherit; text-decoration: none; }
h1, h2, h3 { font-family: var(--font-display); color: var(--color-text); }
.page { width: 210mm; height: 297mm; padding: 15mm 16mm 13mm; display: flex; flex-direction: column; page-break-after: always; overflow: hidden; }
.page:last-child { page-break-after: auto; }
.kicker { font-size: 7.5pt; letter-spacing: .14em; text-transform: uppercase; color: var(--color-highlight-ink); font-weight: 500; }

/* Sidhuvud och sidfot på alla sidor utom omslaget */
.head { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 0.3mm solid var(--color-border); padding-bottom: 3mm; }
.head__title { font-size: 9pt; font-weight: 500; color: var(--color-text); }
.foot { margin-top: auto; font-size: 7.5pt; color: var(--color-text-muted); border-top: 0.3mm solid var(--color-border); padding-top: 2.5mm; display: flex; justify-content: space-between; gap: 6mm; }

/* Omslaget */
.cover__top { display: flex; justify-content: space-between; align-items: baseline; border-bottom: 0.3mm solid var(--color-border); padding-bottom: 4mm; }
.cover__brand { font-size: 10pt; font-weight: 500; color: var(--color-text); }
/* Mosaiken: tio i bredd, alltså fjorton rader med 140 stilar */
.mosaic { display: grid; grid-template-columns: repeat(10, 1fr); gap: 0.8mm; margin-top: 8mm; }
.mosaic img { display: block; width: 100%; aspect-ratio: 1200 / 670; object-fit: cover; border-radius: 0.5mm; }
.cover__title { margin-top: auto; }
.cover__sub { font-size: 14pt; color: var(--color-text-soft); margin-top: 3mm; }
.cover h1 { font-size: 40pt; font-weight: 300; letter-spacing: -.02em; line-height: 1.04; margin-top: 2mm; max-width: 150mm; }
.cover__quote { font-family: var(--font-quote); font-style: italic; font-size: 15pt; line-height: 1.35; color: var(--color-text-soft); margin-top: 6mm; max-width: 120mm; }
.cover__foot { margin-top: 16mm; border-top: 0.3mm solid var(--color-border); padding-top: 5mm; display: flex; justify-content: space-between; font-size: 8.5pt; color: var(--color-text-soft); }

/* Sida 2: så använder du en stil */
.howto h2 { font-size: 27pt; font-weight: 300; letter-spacing: -.015em; line-height: 1.08; margin-top: 1.5mm; }
.howto__lede { font-size: 12.5pt; line-height: 1.4; color: var(--color-text); max-width: 158mm; margin-top: 3mm; }
.steps { display: grid; grid-template-columns: repeat(3, 1fr); gap: 7mm; margin-top: 6mm; }
.steps div { border-top: 0.5mm solid var(--color-accent); padding-top: 2.5mm; }
.steps .n { font-size: 20pt; font-weight: 300; line-height: 1; color: var(--color-accent); }
.steps h3 { font-size: 11.5pt; font-weight: 500; margin: 1.5mm 0 1mm; }
.paper { margin-top: 4.5mm; }
.note { border-left: 1mm solid var(--color-highlight); background: var(--color-bg-alt); padding: 3.2mm 5mm; margin-top: 5mm; color: var(--color-text); }
.tool { display: grid; grid-template-columns: 1.25fr 1fr; gap: 7mm; margin-top: 5mm; border-top: 0.3mm solid var(--color-border); padding-top: 4.5mm; }
.tool h3 { font-size: 11.5pt; font-weight: 500; margin-bottom: 1.5mm; }
.tool h4 { font-size: 7.5pt; letter-spacing: .1em; text-transform: uppercase; color: var(--color-accent); font-weight: 500; margin-bottom: 1mm; }
.tool ul { list-style: none; margin-bottom: 3mm; }
.tool li, .tool p { font-size: 9.2pt; }
.template { border: 0.35mm dashed var(--color-accent); border-radius: 1.5mm; padding: 3.5mm 4.5mm; font-family: 'SF Mono', Menlo, monospace; font-size: 7.9pt; line-height: 1.6; color: var(--color-text); white-space: pre-wrap; margin-top: 2mm; }
.template em { font-style: normal; color: var(--color-highlight-ink); }

/* Sida 3 och framåt: sex stilar per sida */
.grid { flex: 1; display: grid; grid-template-columns: 1fr 1fr; column-gap: 8mm; align-content: space-evenly; row-gap: 4mm; }
.style { display: block; break-inside: avoid; }
.style img { display: block; width: 100%; aspect-ratio: 1200 / 670; object-fit: cover; border-radius: 1.2mm; border: 0.2mm solid var(--color-border); }
.style__cap { display: flex; gap: 2.5mm; align-items: baseline; margin-top: 2.6mm; }
.style__num { flex: none; width: var(--num-width); font-size: 17pt; font-weight: 300; line-height: 1; color: var(--color-accent); letter-spacing: -.01em; }
.style__desc { font-size: 9.4pt; line-height: 1.38; color: var(--color-text-soft); }
.grid--last { flex: none; align-content: start; margin-top: 8mm; }
.closing { margin-top: 12mm; border-top: 0.5mm solid var(--color-accent); padding-top: 5mm; }
.closing h2 { font-size: 22pt; font-weight: 300; letter-spacing: -.01em; }
.closing p { font-size: 11pt; color: var(--color-text); max-width: 150mm; margin-top: 2.5mm; }
.closing .url { font-weight: 500; color: var(--color-accent); }
.closing .license { font-size: 8.5pt; color: var(--color-text-muted); max-width: 150mm; margin-top: 8mm; }
"""


def load_styles() -> list[dict]:
    return json.loads(DATA.read_text(encoding="utf-8"))


def number(style: dict) -> int:
    """'style-12' -> 12."""
    return int(style["id"].removeprefix("style-"))


def web_templates() -> list[str]:
    """De två mallarna i rutan "How to use a style" på stilsidan, som
    kopieringsknapparna där kopierar dem: först den för Gemini Notebook,
    sedan den för ChatGPT och andra bildmodeller."""
    page = WEB_PAGE.read_text(encoding="utf-8")
    box = re.search(r'<section class="style-howto"[^>]*>(.*?)</section>', page, re.S)
    if not box:
        raise SystemExit(f'{WEB_PAGE} saknar rutan <section class="style-howto">')
    found = [html.unescape(t) for t in re.findall(r'data-copy="([^"]*)"', box.group(1))]
    if len(found) != 2 or not all(WEB_SLOT in t for t in found):
        raise SystemExit("Väntade två mallar som slutar med stilluckan i rutan på stilsidan")
    return found


def pdf_template(web_template: str) -> str:
    """Mallen som den står i PDF:en: samma text, men med PDF:ens stillucka."""
    return web_template.replace(WEB_SLOT, PDF_SLOT)


def _template_html(web_template: str) -> str:
    # Luckorna inom [hakparenteser] blir kopparfärgade, som på sajten.
    text = escape(pdf_template(web_template), quote=False)
    return '<div class="template">' + re.sub(r"(\[[^\]]+\])", r"<em>\1</em>", text) + "</div>"


def web_image(style: dict) -> str:
    """Bilden som källfilen pekar på: sajtens egen, 800 px bred."""
    return "../.." + style["image"].replace(".webp", "-800w.webp")


def web_thumb(style: dict) -> str:
    return "../.." + style["image"].replace(".webp", "-400w.webp")


def _foot(page_no: int, pages: int, text: str) -> str:
    return f'<div class="foot"><span>{text}</span><span>{page_no} / {pages}</span></div>'


def _cover(styles: list[dict], thumb) -> str:
    mosaic = "".join(f'<img src="{escape(thumb(s))}" alt="">' for s in styles)
    return (
        '<section class="page cover">'
        '<div class="cover__top"><span class="cover__brand">choosewise.education</span>'
        '<span class="kicker">Infographic styles · Picture catalog</span></div>'
        f'<div class="mosaic">{mosaic}</div>'
        '<div class="cover__title">'
        '<div class="kicker">For teachers and school leaders</div>'
        '<p class="cover__sub">A picture of every style, and a link to its prompt</p>'
        f"<h1>{TITLE}</h1>"
        '<p class="cover__quote">Choose a look here. Copy its prompt on the website. '
        "Then add your own content.</p>"
        "</div>"
        f'<div class="cover__foot"><span>Johan Lindström · choosewise.education</span><span>{DATE}</span></div>'
        "</section>"
    )


def _howto(styles: list[dict], pages: int) -> str:
    notebook, other = web_templates()
    return (
        '<section class="page howto">'
        f'<div class="head"><span class="head__title">{TITLE}</span>'
        '<span class="kicker">Before you start</span></div>'
        '<h2 style="margin-top:8mm">How to use a style</h2>'
        '<p class="howto__lede">A style prompt decides how your infographic looks. '
        "It says nothing about your topic. The content always comes from you.</p>"
        '<div class="steps">'
        '<div><p class="n">1</p><h3>Choose a style</h3>'
        f"<p>Browse the {len(styles)} pictures. Each one shows a style, with its number and a line "
        "about what it suits.</p></div>"
        '<div><p class="n">2</p><h3>Copy its prompt</h3>'
        "<p>Click the picture. The style opens on the website with its prompt showing. "
        "Click <strong>Copy prompt</strong>.</p></div>"
        '<div><p class="n">3</p><h3>Add your content</h3>'
        "<p>Tell the AI the topic, the age group and what to show. Use a template below, "
        "and paste the style prompt on the last line.</p></div>"
        "</div>"
        f'<p class="paper">Reading on paper? Go to <strong>{URL}</strong> and find the style by its number.</p>'
        # Alla exempelbilder handlar om samma ämne (dyslexi och läsning).
        '<p class="note"><strong>The pictures are examples.</strong> They all show the same topic, '
        "so you can compare the styles. Your infographic will show your topic. "
        "Image models still make mistakes in text and facts, so check every label before "
        "the picture reaches your students.</p>"
        # Texterna nedan följer rutan "How to use a style" på stilsidan, där
        # källorna till inställningarna och åldersgränserna står (kontrollerade
        # 23 och 24 november 2026).
        '<div class="tool"><div>'
        "<h3>In Gemini Notebook</h3>"
        "<p>Add your sources, then give Gemini Notebook this instruction for the infographic. "
        "Replace the text in [brackets].</p>"
        f"{_template_html(notebook)}"
        "</div><div>"
        "<h4>Settings</h4>"
        "<ul><li><strong>Language:</strong> English, or your class's language</li>"
        "<li><strong>Orientation:</strong> Landscape</li>"
        "<li><strong>Level of detail:</strong> Standard</li>"
        "<li><strong>Visual style:</strong> none of the built-in styles</li></ul>"
        "<h4>Age limit</h4>"
        "<p>Infographics in Gemini Notebook are only available to users aged 18 and over. "
        "Students under 18 must not use the feature themselves, so you make the infographic "
        "for the class.</p>"
        "</div></div>"
        '<div class="tool"><div>'
        "<h3>In ChatGPT or another image model</h3>"
        "<p>There are no sources there to take facts from, so you write the facts into the prompt.</p>"
        f"{_template_html(other)}"
        "</div><div>"
        "<h4>Good to know</h4>"
        "<ul><li><strong>Model:</strong> one that handles text in images well, such as ChatGPT's Images 2</li>"
        "<li><strong>Facts:</strong> paste only facts you have checked</li>"
        "<li><strong>Format:</strong> landscape is already in the template</li></ul>"
        "<h4>Age limit</h4>"
        "<p>ChatGPT is for users aged 13 and over, or older where your country requires it. "
        "Users under 18 need permission from a parent or guardian. Other tools have their own "
        "age limits, so check them before your students use them.</p>"
        "</div></div>"
        + _foot(2, pages, f"Both templates have a copy button at {URL}")
        + "</section>"
    )


def _style(style: dict, image) -> str:
    n = number(style)
    return (
        f'<a class="style" href="{LINK}#{escape(style["id"])}">'
        f'<img src="{escape(image(style))}" alt="Style {n}">'
        f'<span class="style__cap"><span class="style__num">{n}</span>'
        f'<span class="style__desc">{escape(style["description"])}</span></span></a>'
    )


def _catalog_page(chunk: list[dict], page_no: int, pages: int, image, last: bool) -> str:
    cells = "".join(_style(s, image) for s in chunk)
    first, final = number(chunk[0]), number(chunk[-1])
    closing = ""
    if last:
        # Sista sidan är inte full: under stilarna står en avslutande ruta.
        closing = (
            '<div class="closing"><h2>Found your style?</h2>'
            "<p>Click its picture to open the style on the website, and copy the prompt there. "
            f'On paper, go to <span class="url">{URL}</span> and find the style by its number.</p>'
            "<p>Then add your own topic, age group and facts, with a template from page 2.</p>"
            '<p class="license">The 140 style prompts and this catalog are © Johan Lindström, shared under '
            "CC BY-NC-SA 4.0. You may use, share and adapt them for non-commercial purposes "
            "with attribution.</p></div>"
        )
    return (
        '<section class="page">'
        f'<div class="head"><span class="head__title">{TITLE}</span>'
        f'<span class="kicker">Styles {first}–{final}</span></div>'
        # Numrets bredd följer sidans längsta nummer, så att raderna står i linje.
        f'<div class="grid{" grid--last" if last else ""}" '
        f'style="--num-width: {NUM_WIDTH_MM[len(str(final))]}mm">{cells}</div>'
        f"{closing}"
        + _foot(page_no, pages, f"Click a picture to open the style and copy its prompt · {URL}")
        + "</section>"
    )


def page_count(styles: list[dict]) -> int:
    return 2 + -(-len(styles) // PER_PAGE)


def render_catalog_html(styles: list[dict], image=web_image, thumb=web_thumb) -> str:
    """Hela katalogens HTML-källa. Samma JSON in ger samma text ut.
    image och thumb ger bildadressen för en stil: källfilen pekar på sajtens
    egna bilder, bygget på lättare kopior (se main)."""
    pages = page_count(styles)
    chunks = [styles[i:i + PER_PAGE] for i in range(0, len(styles), PER_PAGE)]
    out = [_cover(styles, thumb), _howto(styles, pages)]
    out += [
        _catalog_page(chunk, i, pages, image, last=(chunk is chunks[-1] and len(chunk) < PER_PAGE))
        for i, chunk in enumerate(chunks, start=3)
    ]
    return (
        '<!DOCTYPE html>\n<html lang="en">\n<head>\n<meta charset="UTF-8">\n'
        f"<title>{TITLE}</title>\n"
        "<!-- Generated by exports/build-infographic-styles-catalog-pdf.py from "
        "infographic-styles/styles-en.json and infographic-styles/index.html. "
        "Edit those or the script, not this file. -->\n"
        '<link rel="stylesheet" href="../../exports/_guide-print.css">\n'
        f"<style>{STYLE}</style>\n</head>\n<body>\n"
        + "\n".join(out)
        + "\n</body>\n</html>\n"
    )


def _jpeg_copies(styles: list[dict], folder: Path) -> tuple[dict, dict]:
    """Lättare kopior av bilderna till PDF:en. Pekar HTML:en direkt på sajtens
    webp-filer bäddar Chrome in dem omkodade och PDF:en blir flera gånger
    större; JPEG bäddas in som den är."""
    from PIL import Image

    big, small = {}, {}
    for style in styles:
        source = Image.open(ROOT / style["image"].lstrip("/")).convert("RGB")
        # 640 px räcker till 85 mm bredd i katalogen (cirka 190 punkter per tum),
        # 180 px till omslagets mosaik. Hela PDF:en blir då cirka 8 MB.
        for target, width, quality in ((big, 640, 70), (small, 180, 68)):
            copy = source.resize((width, round(source.height * width / source.width)), Image.LANCZOS)
            path = folder / f'{style["id"]}-{width}.jpg'
            copy.save(path, "JPEG", quality=quality, optimize=True)
            target[style["id"]] = path.as_uri()
    return big, small


def main() -> None:
    from playwright.sync_api import sync_playwright

    styles = load_styles()
    SRC.parent.mkdir(parents=True, exist_ok=True)
    SRC.write_text(render_catalog_html(styles), encoding="utf-8")

    # PDF:en renderas ur en tillfällig kopia av källan som pekar på JPEG-
    # kopiorna. Den ligger bredvid källan så att sökvägen till CSS:en stämmer.
    with tempfile.TemporaryDirectory() as tmp:
        big, small = _jpeg_copies(styles, Path(tmp))
        render = SRC.with_name(".build-" + SRC.name)
        render.write_text(
            render_catalog_html(styles, image=lambda s: big[s["id"]], thumb=lambda s: small[s["id"]]),
            encoding="utf-8",
        )
        try:
            with sync_playwright() as p:
                browser = p.chromium.launch()
                page = browser.new_page()
                page.goto(render.as_uri(), wait_until="networkidle")
                page.emulate_media(media="print")
                page.pdf(path=str(DST), format="A4", print_background=True,
                         margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
                         prefer_css_page_size=True)
                browser.close()
        finally:
            render.unlink()
    print(f"Built {DST.relative_to(ROOT)} from {SRC.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
