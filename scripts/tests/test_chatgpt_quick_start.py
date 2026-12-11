"""ChatGPT-guiden och dess quick start ska nämna samma sex funktioner och
samma två adresser.

Quick starten står utanför ytvakten med avsikt (spec §4.3): ytvakten
jämför bara guidens printyta mot inventeringen. Testerna här vaktar två
saker:

- Funktionernas NAMN, där de står som namn: quick startens sex kort,
  guidens sex funktionsrubriker i Del 2 och funktionskolumnen i tabellen
  på sidan 17 ska vara exakt SIX, i den ordningen. Döps ett kort, en
  rubrik eller en tabellrad om blir det rött. Mönstren läser rå HTML,
  eftersom det är elementen som bär namnen.
- Att namnen och de två adresserna STÅR i texten: den synliga texten,
  läst som ytvakten läser en yta (normaliserad, så en kommentar räknas
  inte som träff). Det testet ser bara att strängen finns någonstans
  ("Memory" finns också i "Memory summary"), inte var den står; det är
  därför namntestet finns.
"""
from __future__ import annotations

import re
from pathlib import Path

import pytest

from . import surfacecheck

ROOT = Path(__file__).resolve().parents[2]
EP = ROOT / "_unpublished" / "exports" / "chatgpt-print-a4-en.html"
QS = ROOT / "_unpublished" / "exports" / "chatgpt-quick-start-en.html"

SIX = ("Projects", "Images", "Study mode", "Deep research", "Voice", "Memory")
ADDRESSES = ("choosewise.education/visual-codes/", "choosewise.education/visual-codes/study/")


def visible_text(path: Path) -> str:
    """Mallens synliga text, samma väg som `surfacecheck.read_surfaces`:
    <script>/<style> bort, taggar (och kommentarer) blir mellanslag,
    sedan `surfacecheck.normalise`."""
    raw = path.read_text(encoding="utf-8")
    return surfacecheck.normalise(
        surfacecheck._TAG.sub(" ", surfacecheck._SCRIPT.sub(" ", raw)))


# Var funktionsnamnen står som namn: quick startens kort, guidens rubriker
# "1. Projects" … "6. Memory" och tabellens funktionskolumn på sidan 17.
NAMED_PLACES = {
    "quick-start-cards": (QS, r'<span class="name">(.*?)</span>'),
    "guide-headings": (EP, r'<h3>\d\. (.*?)</h3>'),
    "overview-table": (EP, r'<td class="overview-table__feature">(.*?)</td>'),
}


@pytest.mark.parametrize("place", NAMED_PLACES)
def test_chatgpts_six_features_carry_the_same_names_in_the_same_order(place):
    path, pattern = NAMED_PLACES[place]
    assert re.findall(pattern, path.read_text(encoding="utf-8")) == list(SIX)


@pytest.mark.parametrize("surface", [EP, QS], ids=["guide", "quick-start"])
@pytest.mark.parametrize("needle", SIX + ADDRESSES)
def test_chatgpts_guide_and_quick_start_carry_the_six_features_and_both_addresses(surface, needle):
    assert needle in visible_text(surface)


# Den nakna adressen är ett prefix till Study codes-adressen, så testet
# ovan ser den inte försvinna så länge studieadressen står kvar.
@pytest.mark.parametrize("surface", [EP, QS], ids=["guide", "quick-start"])
def test_chatgpts_guide_and_quick_start_print_the_visual_codes_address_on_its_own(surface):
    assert re.search(r"choosewise\.education/visual-codes/(?!study/)", visible_text(surface))


def test_chatgpts_quick_start_carries_no_skeleton_marker():
    assert "CHATGPT-SKELETON" not in QS.read_text(encoding="utf-8")
