"""Webbytan och printytan ska vara överens om de volatila värdena.

Per språk, inte mellan språk: den svenska guiden prissätter i kronor
med avsikt, och en vakt som krävde samma värde över språkgränsen vore
röd från första dagen och alltså värdelös.

Vakten jämför bara de värden inventeringen pekar ut. Ytorna skiljer sig
40 % i formulering med avsikt; ordagrann likhet vore fel krav.
"""
from __future__ import annotations

import pytest

from . import factinventory, surfacecheck
from .factinventory import Row


def test_comparison_normalises_whitespace_and_dashes():
    """Granskningsfokus 3: typografi får inte göra vakten falskt röd."""
    assert surfacecheck.normalise("~$20\u00a0/ mo") == surfacecheck.normalise("~$20 / mo")
    assert surfacecheck.normalise("april–2026") == surfacecheck.normalise("april-2026")
    assert surfacecheck.normalise("a  b\n c") == surfacecheck.normalise("a b c")


def test_reports_a_value_missing_from_one_surface():
    rows = [Row("P01", "en", "Second edition", "aktiv")]
    surfaces = {("en", "web"): "Second edition, October 2026", ("en", "print"): "First edition"}
    problems = surfacecheck.check(rows, surfaces)
    assert [p.kind for p in problems] == ["saknas_på_en_yta"]
    assert "print" in problems[0].detail


def test_checker_separates_typo_from_missing_on_one_surface():
    """Granskningsfokus 2: en sträng som finns ingenstans är ett stavfel
    i inventeringen, inte ett innehållsfel — annars letar redaktören fel."""
    rows = [Row("P02", "en", "Tredje upplagan", "aktiv")]
    surfaces = {("en", "web"): "Second edition", ("en", "print"): "Second edition"}
    problems = surfacecheck.check(rows, surfaces)
    assert [p.kind for p in problems] == ["finns_ingenstans"]


def test_a_print_only_guide_is_compared_only_against_its_print_surface():
    rows = [Row("O01", "en", "ChatGPT for educators", "aktiv")]
    surfaces = {("en", "print"): "ChatGPT for educators"}
    assert surfacecheck.check(rows, surfaces) == []


def test_a_print_only_guide_still_reports_a_value_that_is_nowhere():
    rows = [Row("O02", "en", "Third edition", "aktiv")]
    surfaces = {("en", "print"): "First edition"}
    assert [p.kind for p in surfacecheck.check(rows, surfaces)] == ["finns_ingenstans"]


def test_a_reintroduced_claim_on_a_print_only_guide_is_red():
    rows = [Row("O03", "en", "free through June 2027", "borttaget")]
    surfaces = {("en", "print"): "It is free through June 2027."}
    problems = surfacecheck.check(rows, surfaces)
    assert [p.kind for p in problems] == ["återinfört"]
    assert "printytan" in problems[0].detail


def test_a_row_in_a_language_the_guide_lacks_is_nowhere():
    # Engelsk motpart med, annars tillkommer saknar_motpart och testet
    # pinnar två saker i stället för en.
    rows = [Row("O04", "en", "ChatGPT for educators", "aktiv"),
            Row("O04", "sv", "ChatGPT för lärare", "aktiv")]
    surfaces = {("en", "print"): "ChatGPT for educators"}
    assert [p.kind for p in surfacecheck.check(rows, surfaces)] == ["finns_ingenstans"]


@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_every_language_in_the_map_has_a_print_surface(guide):
    surfaces = surfacecheck.surfaces_for(guide)
    langs = {lang for lang, _ in surfaces}
    missing = sorted(lang for lang in langs if (lang, "print") not in surfaces)
    assert not missing, f"{guide}: språk utan printyta i kartan: {missing}"


def test_a_removed_claim_that_stays_removed_is_green():
    """Granskningsfokus 4: ett utgånget påstående ska inte göra vakten
    röd för alltid. `borttaget` kräver frånvaro, inte tystnad."""
    rows = [Row("P03", "en", "Cowork is a tab inside Claude Desktop", "borttaget")]
    surfaces = {("en", "web"): "Cowork is a way of working", ("en", "print"): ""}
    assert surfacecheck.check(rows, surfaces) == []


def test_a_removed_claim_written_back_in_turns_the_guard_red():
    """Förbudsvakten själv. Hålet våg 2b lämnade: varje rad letade efter
    det korrekta påståendet och var tyst om huruvida det felaktiga också
    stod där. En redaktör som skrev tillbaka ett struket påstående mötte
    inget motstånd alls."""
    rows = [Row("P22", "en", "extended thinking", "borttaget")]
    surfaces = {("en", "web"): "Pro adds extended thinking", ("en", "print"): ""}
    problems = surfacecheck.check(rows, surfaces)
    assert [p.kind for p in problems] == ["återinfört"]
    assert "web" in problems[0].detail


def test_a_reintroduced_claim_names_every_surface_it_stands_on():
    """Felmeddelandet ska säga var strängen står, inte bara att den gör
    det — annars får redaktören leta på fyra ytor."""
    value = "Cowork sits as a tab inside Claude Desktop"
    rows = [Row("P06", "en", value, "borttaget")]
    surfaces = {("en", "web"): value, ("en", "print"): value}
    problems = surfacecheck.check(rows, surfaces)
    assert [p.kind for p in problems] == ["återinfört"]
    assert "webbytan" in problems[0].detail and "printytan" in problems[0].detail


def test_a_removed_row_needs_no_counterpart_in_the_other_language():
    """`saknar_motpart` finns för att kronvärdet inte får rättas utan
    dollarvärdet. En struken sträng bär ingen sådan koppling, och en
    svensk förbudsrad utan engelsk syskonrad är helt legitim."""
    rows = [Row("P12", "sv", "enklare än ChatGPT:s custom GPTs", "borttaget")]
    surfaces = {("sv", "web"): "", ("sv", "print"): ""}
    assert surfacecheck.check(rows, surfaces) == []


def test_derived_rows_require_their_source_row_to_be_resolved():
    """Granskningsfokus 5: kronpriset hänger på dollarpriset. Finns en
    svensk rad för ett id, måste den engelska för samma id också finnas,
    annars kan den ena rättas utan den andra."""
    rows = [Row("P04", "sv", "ca 200 kr / mån", "aktiv")]
    surfaces = {("sv", "web"): "ca 200 kr / mån", ("sv", "print"): "ca 200 kr / mån"}
    problems = surfacecheck.check(rows, surfaces)
    assert any(p.kind == "saknar_motpart" for p in problems)


def test_an_english_only_row_needs_no_swedish_counterpart():
    """Granskningsfokus 5, andra riktningen: ett engelskt påstående får
    sakna svensk motsvarighet helt legitimt — bara kronvärdet hänger på
    dollarvärdet och får inte rättas ensamt, inte tvärtom."""
    rows = [Row("P05", "en", "Second edition", "aktiv")]
    surfaces = {("en", "web"): "Second edition", ("en", "print"): "Second edition"}
    problems = surfacecheck.check(rows, surfaces)
    assert not any(p.kind == "saknar_motpart" for p in problems)


def test_comparison_unescapes_html_entities():
    """Granskningsfokus 1: Copilots rubriker bär `&amp;`. En vaktrad
    skriven som läsaren ser den ska matcha markupen, inte tvingas skriva
    om sig till entiteten."""
    assert surfacecheck.normalise("Compliance &amp; licensing") == \
           surfacecheck.normalise("Compliance & licensing")
    assert surfacecheck.normalise("13&nbsp;+") == surfacecheck.normalise("13 +")


def test_an_unknown_guide_is_a_loud_error():
    """Granskningsfokus 4: en guide som inte finns får inte ge en tom
    ytkarta — då vaktar vakten ingenting och är grön för det."""
    # Namnet måste vara ett som aldrig kan bli en guide. Här stod
    # `gemini` fram till Task 12 — ett sentinelvärde som slutade vakta
    # någonting i samma sekund som Gemini lades in i kartan, och i
    # stället gjorde testet rött. Felet ska dessutom räkna upp de kända
    # guiderna, så att det berättar vad som fanns att välja på.
    absent = "ingen-sådan-guide"
    with pytest.raises(KeyError) as exc:
        surfacecheck.surfaces_for(absent)
    assert all(g in str(exc.value) for g in surfacecheck.GUIDES)

    with pytest.raises(KeyError) as inv_exc:
        factinventory.inventory_path(absent)
    assert all(g in str(inv_exc.value) for g in surfacecheck.GUIDES)


@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_every_guide_has_an_inventory_file(guide):
    """Granskningsfokus 4, andra halvan: en guide i ytkartan utan
    inventering kan aldrig få en vaktrad, och vakten vore tyst om det."""
    assert factinventory.inventory_path(guide).exists()


@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_every_guide_surface_file_exists(guide):
    for (lang, where), rel in surfacecheck.surfaces_for(guide).items():
        assert (surfacecheck.ROOT / rel).is_file(), f"{guide} {lang}/{where}: {rel} saknas"


# Guider vars samtliga ytor ligger under _unpublished/, som Pages inte
# serverar. Claude är publicerad; de andra tas i sina egna rundor.
UNPUBLISHED_GUIDES = ("copilot", "gemini", "apple-intelligence", "ai-for-students", "chatgpt")


@pytest.mark.parametrize("guide", UNPUBLISHED_GUIDES)
def test_unpublished_guides_surfaces_are_under_unpublished(guide):
    """Granskningsfokus 5 i Copilot-rundan, i dag för varje opublicerad
    guide: pekar kartan på `guides/<guide>/` läser vakten en fil som inte
    finns — eller en dag den fel.

    Antalet ytor vaktas inte här längre: det gör
    test_every_language_in_the_map_has_a_print_surface och diskskanningen
    av webbytorna nedan, så att en guide utan webbyta går att kartlägga.

    Ett läge är känt och accepterat: raderas en webbyta OCH dess rad i
    kartan i samma ändring är sviten grön. Diskskanningen hittar då ingen
    okartlagd fil, och kartan pekar inte på någon fil som saknas. Det
    följer av att specen (§4.3) valde bort en uttrycklig lista över
    förväntade ytor per guide — den vore ännu en lista att hålla i takt
    med kartan."""
    rels = list(surfacecheck.surfaces_for(guide).values())
    assert all(rel.startswith("_unpublished/") for rel in rels), rels


def test_every_unpublished_guide_is_in_the_surface_map():
    """Listan ovan får inte glida ifrån ytkartan. En guide som läggs i
    kartan men inte här tappar sin sökvägsvakt tyst.

    HÄRLEDD, inte jämförd. Fram till slutgranskningen av Gemini-rundan
    stod här `set(UNPUBLISHED_GUIDES) <= set(surfacecheck.GUIDES)` — en
    delmängd vänd åt det håll som bara fångar ett stavfel i listan, och
    inte det docstringen namnger. Granskaren bevisade det genom att
    lägga en fjärde guide med fyra `_unpublished/`-sökvägar i kartan
    utan att röra listan: 7 passed, båda sökvägsvakterna gröna, och
    guidens sökvägsvakt tyst borta.

    Därför räknas mängden nu fram ur kartan i stället. Båda riktningarna
    fångas: en opublicerad guide som saknas i listan, OCH en publicerad
    som står där.
    """
    derived = {g for g in surfacecheck.GUIDES
               if all(rel.startswith("_unpublished/")
                      for rel in surfacecheck.surfaces_for(g).values())}
    assert derived == set(UNPUBLISHED_GUIDES), (
        f"UNPUBLISHED_GUIDES={sorted(UNPUBLISHED_GUIDES)} men kartan ger "
        f"{sorted(derived)}; saknas: {sorted(derived - set(UNPUBLISHED_GUIDES))}, "
        f"borde inte stå där: {sorted(set(UNPUBLISHED_GUIDES) - derived)}")
    assert "claude" not in UNPUBLISHED_GUIDES


# ---- Varje guide-webbyta, opublicerad som publicerad, ska ha en synlig funktion ----
#
# Webbytorna behålls BARA för att vara andra halvan i den här vakten:
# guiderna distribueras via Skool, inte via sajten (omfångsbeslutet
# 2026-10-13), så de publiceras aldrig. Fram till nu stod det skyddet bara
# i docs/blueprint-handoff.md, och en städrunda som läser filträdet såg
# fyra opublicerade HTML-sidor utan uppenbar funktion.
#
# Skuldlistan som tidigare stod här (UNMAPPED_GUIDE_SURFACES) hade en enda
# post, ai-for-students, och den posten är nu betald: guiden står i
# surfacecheck.GUIDE_SURFACES och har sin påståendeinventering. En tom
# lista med kvarvarande ruttnandevakt vore grön av fel skäl, så listan och
# dess ruttnandevakt (test_the_debt_list_cannot_rot) ströks tillsammans —
# samma regel som Apple-rundans historik ovan beskriver för
# MEASURE_ONLY_INVENTORIES.


def _guide_web_surfaces_on_disk() -> set:
    """Varje guide-webbyta som faktiskt ligger på disk: de opublicerade i
    _unpublished/guides/ (engelska) och _unpublished/sv/guider/ (svenska),
    och de publicerade i guides/ och sv/guider/.

    Läst ur filträdet, inte ur en lista — det är hela poängen: en ny
    katalog ska synas utan att någon kommer ihåg att skriva upp den.
    """
    return {p.relative_to(surfacecheck.ROOT).as_posix()
            for pattern in ("_unpublished/guides/*/index.html",
                            "_unpublished/sv/guider/*/index.html",
                            "guides/*/index.html",
                            "sv/guider/*/index.html")
            for p in surfacecheck.ROOT.glob(pattern)}


def test_every_guide_web_surface_is_accounted_for():
    """En guide-webbyta utan synlig funktion ska göra sviten röd, vare
    sig den är opublicerad eller publicerad.

    Mäts enbart mot surfacecheck.GUIDE_SURFACES — ingen undantagslista.
    En okartlagd sida under _unpublished/guides/ ser för en städrunda ut
    som skräp, och den som slänger den tar bort halva
    ytkonsistensvakten utan att något blir rött.

    De publicerade webbytorna (i dag Claudes, guides/claude/ och
    sv/guider/claude/) skannas av ett annat skäl. Förr jämförde
    surfacecheck.check() alltid mot både webbytan och printytan, så en
    webbyta som ströks ur kartan gav en tom yta och rött. Sedan check()
    bara jämför mot de ytor kartan anger (spec §4.3) jämförs Claudes
    vaktrader då mot printytan ensam och förblir gröna. Nu fångar
    diskskanningen strykningen i stället, eftersom filen ligger kvar på
    disk utan rad i kartan.
    """
    mapped = {rel for guide in surfacecheck.GUIDES
              for rel in surfacecheck.surfaces_for(guide).values()}
    unaccounted = _guide_web_surfaces_on_disk() - mapped
    assert not unaccounted, (
        f"guide-webbytor utan synlig funktion: {sorted(unaccounted)}. "
        "Kartlägg ytan i surfacecheck.GUIDE_SURFACES och skriv en "
        "påståendeinventering för den.")


# Historik: fram till runda 2 Task 2 fanns här en MEASURE_ONLY_INVENTORIES
# med precis en post, "apple-intelligence". Skälet var att den guidens
# påståendeinventering ännu bara var en MÄTNING och inte en rättelse —
# varje rad var `aktiv` och ingen var `borttaget`, därför att runda 1
# kartlade guiden utan att röra dess prosa. De två vakterna nedan antog
# att varje kartlagd guide redan har strukna påståenden (sant för
# Claude, Copilot och Gemini, vars rundor skrev om guiden OCH skrev
# inventeringen i samma svep); Apple var den första guiden som
# kartlades i en egen mät-och-vakta-runda, och antagandet syntes först
# då. Task 2 lade guidens första `borttaget`-rad och gjorde listan tom —
# en tom lista med kvarvarande ruttnandevakt vore grön av fel skäl, så
# listan, dess ruttnandevakt och de två undantagsgrenar som läste den
# ströks tillsammans. `borttaget`-kravet gäller nu varje guide utan
# undantag.


@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_every_guides_guard_block_is_not_empty(guide):
    """Ett tömt vaktblock gör de tre vakterna nedan grönt av fel skäl.

    De tre läser raderna och påstår något om varje — med noll rader
    passerar de utan att vakta något. Den här raden är det som gör ett
    tömt block rött, och den gäller varje guide i ytkartan: en vakt som
    bara skyddade Claudes block lämnade Copilots tömbart.
    """
    rows = factinventory.load(factinventory.inventory_path(guide))
    assert [r for r in rows if r.status == "aktiv"], f"{guide}: inga aktiv-rader"
    assert [r for r in rows if r.status == "borttaget"], f"{guide}: inga borttaget-rader"


def _rows(guide: str, status: str) -> list:
    return [r for r in factinventory.load(factinventory.inventory_path(guide))
            if r.status == status]


@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_the_real_inventory_parses_and_the_real_surfaces_agree(guide):
    rows = _rows(guide, "aktiv")
    problems = surfacecheck.check(rows, surfacecheck.read_surfaces(guide))
    assert not problems, "\n".join(
        f"{p.id} [{p.lang}] {p.kind}: {p.detail}" for p in problems)


@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_the_real_forbidden_list_is_absent_from_the_real_surfaces(guide):
    rows = _rows(guide, "borttaget")
    problems = surfacecheck.check(rows, surfacecheck.read_surfaces(guide))
    assert not problems, "\n".join(
        f"{p.id} [{p.lang}] {p.kind}: {p.detail}" for p in problems)


@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_the_real_forbidden_list_would_catch_a_reintroduction(guide):
    """Fälla 2: en vakt som inte setts bli röd vaktar ingenting. Här
    skrivs ett verkligt struket påstående tillbaka i en kopia av den
    verkliga engelska printytan, och bara det id:t ska bli rött.

    Offret är den kortaste engelska förbudsraden, inte ett hårdkodat id —
    annars måste varje ny guide redigera testet. Precondition-assert:en
    håller valet ärligt, för innehåller offrets värde en annan förbudsrad
    blir två id:n röda och likhetsjämförelsen vore fel krav."""
    rows = [r for r in _rows(guide, "borttaget") if r.lang == "en"]
    assert rows, f"{guide}: inga engelska borttaget-rader — en guide tappar inte sina förbudsrader tyst"
    victim = min(rows, key=lambda r: len(r.value))
    needle = surfacecheck.normalise(victim.value)
    assert not [r for r in rows
                if r.id != victim.id
                and surfacecheck.normalise(r.value) in needle], \
        f"{victim.id}:s värde innehåller en annan förbudsrad — välj ett annat offer"

    surfaces = dict(surfacecheck.read_surfaces(guide))
    surfaces[("en", "print")] += " " + victim.value
    problems = surfacecheck.check(rows, surfaces)
    assert [(p.id, p.lang, p.kind) for p in problems] == \
           [(victim.id, "en", "återinfört")]
