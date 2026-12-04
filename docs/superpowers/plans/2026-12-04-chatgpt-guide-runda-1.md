# ChatGPT-guiden, runda 1: mät, inventera, bygg skelettet och vakta

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Ta fram faktainventeringen för `ChatGPT for educators`, bygg ett skelett av guiden och quick starten som renderas till riktiga PDF:er, och registrera guiden i varje vaktlager — innan en mening brödtext skrivs.

**Architecture:** Guiden är en print-only-guide (ingen webbyta). Ytvakten generaliseras först så att den jämför mot de ytor kartan anger. Inventeringen skrivs ur primärkällor lästa ordagrant. Skelettet kopieras ur Apple-guidens mallar och bär en unik markör som leveransvakten stoppar tills runda 2 har renderat en ren guide. Rundan slutar i en grindrapport till Johan.

**Tech Stack:** HTML/CSS-mallar (`exports/_guide-print.css`, Blueprint-tokens), Playwright (Chromium) + pypdf för rendering, pytest-sviten i `scripts/tests/`, `pdftotext` för PDF-text.

**Spec:** `docs/superpowers/specs/2026-12-04-chatgpt-guide-design.md` (godkänd 2026-12-04). Läs den före varje uppgift. Planen argumenterar ur specen; där de verkar säga olika gäller specen och avvikelsen rapporteras.

## Global Constraints

- Arbetskatalog: `/Users/johan/Projekt/Choosewise/choosewise-education/.worktrees/chatgpt-guide`, gren `feat/chatgpt-guide-runda-1`. Kör allt därifrån.
- Interpreter: **`/usr/bin/python3`** — den enda med pytest, Playwright och Pillow.
- Sviten: `/usr/bin/python3 -m pytest scripts/tests -q -p no:cacheprovider --deselect scripts/tests/test_prompt_pdf_parity.py` (den filens facit ligger maskinlokalt i `/tmp` och hör inte till rundan, spec §7.7).
- Guidenyckel: `chatgpt`. Inventeringens id-prefix: `O` (O01, O02 …). Johans inloggade frågor: `Q1`, `Q2` …
- Titel, ordagrant: `ChatGPT for educators` (omslag, löpande sidfot, quick start).
- Språk i guidens text: **amerikansk engelska** (students, math, -ize). Noll `Swedish`, `Sweden`, `IMY`.
- Filer som skapas, exakt:
  - `docs/guide-facts-chatgpt.md`
  - `_unpublished/exports/chatgpt-print-a4-en.html`
  - `_unpublished/exports/chatgpt-quick-start-en.html`
  - `exports/build-chatgpt-pdf.py`
  - `exports/build-chatgpt-quickstart-pdf.py`
  - `_unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf`
  - `_unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf`
  - `_unpublished/assets/images/guides/chatgpt/part-{1,2,3}-opener.webp` (platshållare, 1600 × 893 px)
- Skelettmarkören, ordagrant: `CHATGPT-SKELETON`. Den får inte förekomma i någon annan guides filer.
- Ingen Crestiora-typografi: inga `Playfair`, `'Inter'`, `"Inter"`, inga Google Fonts-länkar, inga `#1B2733`/`#C8A86B`/`#F6F3EE`.
- Endast `_unpublished/`, `docs/`, `scripts/` och `exports/` får ändras. Ingen publicerad fil rörs.
- `docs/` står i `.gitignore` men spårade filer där läggs till med `git add -f` (husets praxis; `_config.yml` utesluter `docs` från Pages).
- Varje commit-meddelande slutar med raden `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **Vakter bevisas röda i en engångsworktree**, aldrig i arbetsträdet: `git worktree add --detach .worktrees/redproof HEAD`, bryt, kör, notera, `git worktree remove --force .worktrees/redproof`. Spec §7.3.
- Aldrig bar `git stash`. Aldrig `git checkout -- <fil>` för att återställa ett vaktprov.
- Källor läses **ordagrant**: rå HTML hämtas (`curl -sL`) och texten extraheras lokalt med Python. Svarar sidan 403/tom, ladda den med Playwright och läs `document.body.innerText`. Ingen uppgift får komma från en sammanfattande hämtning (WebFetch eller annan modell). Metoden noteras per källa.
- Inga personuppgifter om Johan i förfrågningar till externa tjänster.

## Review Focus

1. **En uppgift i inventeringen som i själva verket kom ur en sammanfattning, inte ur källans ordalydelse.** Varje post ska bära ordagrant citat + hämtmetod; Task 2 och 3 slutar med en kontroll som letar poster utan citat.
2. **Generaliseringen av ytvakten gör en befintlig fyrytsguide tyst svagare.** Task 1 bevisar rött för var och en av Copilots fyra ytor, en i taget.
3. **Skelettet ser färdigt ut på en sida där markören saknas.** Task 4 kontrollerar med `pdftotext` att markören står på varje sida utom omslaget, och Task 6 låter leveransvakten bära markören.
4. **Quick start-skelettet bär ett tal framför `-page`** och fäller `test_every_bare_page_number_in_a_quick_start_is_accounted_for`. Task 4 kontrollerar att `\d+-page` inte förekommer i skelettets quick start.
5. **Platshållarbilderna får andra mått än de riktiga fotona** och runda 2:s byte ändrar bildinventeringen oväntat. Task 4 kontrollerar 1600 × 893 px.

---

## Utgångsläge (mätt 2026-12-04, före Task 1)

`main` = `599076dc`. Grenen har två commits (specen). Sviten i en orörd utcheckning:
**3203 passed, 0 failed, 1 skipped, 0 xfailed, 0 xpassed** (17 bortvalda: `test_prompt_pdf_parity.py`).

---

### Task 1: Ytvakten klarar en guide med bara printyta

Spec §4.3. Ingen ChatGPT-fil skapas här — uppgiften gör vakten redo och bevisar att den inte blivit svagare.

**Files:**
- Modify: `scripts/tests/surfacecheck.py` (`check()`, rad ~117–152)
- Modify: `scripts/tests/test_guide_surface_consistency.py` (`test_unpublished_guides_surfaces_are_under_unpublished` rad ~147–154, `_guide_web_surfaces_on_disk` rad ~200–207, `test_the_real_forbidden_list_would_catch_a_reintroduction` rad ~271–295)

**Interfaces:**
- Produces: `surfacecheck.check(rows, surfaces)` jämför varje rad bara mot de nycklar `(row.lang, where)` som finns i `surfaces`. En `aktiv`-rad vars språk inte har någon yta alls ger `finns_ingenstans`.

- [ ] **Step 1: Mät utgångsläget**

Kör sviten (Global Constraints). Skriv in siffrorna i planens rad "Utgångsläge" ovan. Förväntat: noll failed. Är något rött: kör `git fetch` och mät på `origin/main` i en engångsworktree innan det kallas preexisterande; rapportera och stanna.

- [ ] **Step 2: Skriv de fallerande testerna** i `test_guide_surface_consistency.py`

```python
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
    rows = [Row("O04", "sv", "ChatGPT för lärare", "aktiv")]
    surfaces = {("en", "print"): "ChatGPT for educators"}
    assert [p.kind for p in surfacecheck.check(rows, surfaces)] == ["finns_ingenstans"]

@pytest.mark.parametrize("guide", surfacecheck.GUIDES)
def test_every_language_in_the_map_has_a_print_surface(guide):
    surfaces = surfacecheck.surfaces_for(guide)
    langs = {lang for lang, _ in surfaces}
    missing = sorted(lang for lang in langs if (lang, "print") not in surfaces)
    assert not missing, f"{guide}: språk utan printyta i kartan: {missing}"
```

- [ ] **Step 3: Kör dem och se dem falla**

Run: `/usr/bin/python3 -m pytest scripts/tests/test_guide_surface_consistency.py -q -p no:cacheprovider -k "print_only or language_the_guide_lacks or print_surface"`
Expected: `test_a_print_only_guide_is_compared_only_against_its_print_surface` FAIL (`saknas_på_en_yta` där `[]` väntades). De fyra övriga PASS redan — de pinnar beteende som ska överleva ändringen (en sträng som finns ingenstans, ett återinfört påstående på printytan, en rad i ett språk guiden saknar, och att alla fyrytsguider har print).

- [ ] **Step 4: Ändra `check()`** så att `hits` bara byggs över `where in ("web", "print")` där `(row.lang, where) in surfaces`. Resten av funktionen oförändrad.

- [ ] **Step 5: Ändra de tre befintliga vakterna**
  - `test_unpublished_guides_surfaces_are_under_unpublished`: stryk `assert len(rels) == 4`; behåll kravet att varje sökväg börjar med `_unpublished/`. Docstringen säger att antalet ytor nu vaktas av `test_every_language_in_the_map_has_a_print_surface` och diskskanningen.
  - `_guide_web_surfaces_on_disk()`: lägg till globbet `_unpublished/sv/guider/*/index.html` bredvid `_unpublished/guides/*/index.html`. Uppdatera docstringen.
  - `test_the_real_forbidden_list_would_catch_a_reintroduction`: skriv in offret i `("en", "print")` i stället för `("en", "web")`. Varje guide har en engelsk printyta (testet i steg 2).

- [ ] **Step 6: Kör hela filen**

Run: `/usr/bin/python3 -m pytest scripts/tests/test_guide_surface_consistency.py -q -p no:cacheprovider`
Expected: alla PASS.

- [ ] **Step 7: Bevisa rött i en engångsworktree** — fyra prov, ett i taget, för Copilot i `surfacecheck.GUIDE_SURFACES`: ta bort `("en","web")`, sedan `("en","print")`, sedan `("sv","web")`, sedan `("sv","print")`. Kör filen efter varje borttagning.
Expected: varje prov ger minst ett rött test (engelsk webb → `test_every_unpublished_guide_web_surface_is_accounted_for`; engelsk print → `test_every_language_in_the_map_has_a_print_surface`; svensk webb → diskskanningen; svensk print → printregeln). Notera vilket test som föll för varje prov i commit-meddelandet. Riv engångsworktreen.

- [ ] **Step 8: Kör hela sviten.** Expected: samma siffror som steg 1 plus de nya testerna, noll failed.

- [ ] **Step 9: Commit**

```bash
git add scripts/tests/surfacecheck.py scripts/tests/test_guide_surface_consistency.py
git add -f docs/superpowers/plans/2026-12-04-chatgpt-guide-runda-1.md
git commit -m "test(guides): ytvakten jämför mot de ytor kartan anger — redo för en guide utan webbyta

Rödprov för Copilot: <de fyra proven och vilket test som föll>

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 2: Inventeringen, del 1 — konton, data och elever

Spec §5.1 (punkterna Planerna, ChatGPT for Teachers, Nationella avtal, Data, Åldersgränser och elever) och §1 (tre vägar till ett konto).

**Files:**
- Create: `docs/guide-facts-chatgpt.md`

**Interfaces:**
- Produces: dokumentet med rubrikerna `## Hur källorna lästes`, `## Poster`, `## Frågor till Johans inloggade konto` och `## Vaktblocket` (tomt ```guard-block med bara kommentarer — fylls i Task 5). Poster O01–O(n) med kolumnerna `id | påstående | ämne | källa (URL, hämtad datum, metod) | ordagrant citat | verdikt`.
- Verdikt-tokens, exakt: `belagt`, `motstridigt`, `obelagt`, `inaktuellt`, `väntar på Qn`. Cellen börjar med sin token.

- [ ] **Step 1: Skapa dokumentet** med husets form (se `docs/guide-facts-apple-intelligence.md` och `docs/guide-facts-claude.md` som förlagor): titeln `# Påståendeinventering — ChatGPT-guiden`, en ingress som säger att inventeringen skrivs **före** guiden och är auktoriteten texten svarar mot, och avsnittet `## Hur källorna lästes` med regeln om ordagrann läsning (Global Constraints).

- [ ] **Step 2: Planerna.** En post per plan: Free, Go, Plus, Pro, Business, Enterprise, Edu. Pris i USD (månads- och årspris om båda finns), vad planen ger som rör en lärare, och tillgänglighet utanför USA. Primärkälla: `chatgpt.com/pricing` och OpenAIs hjälpartiklar.

- [ ] **Step 3: ChatGPT for Teachers.** Vem som kvalificerar sig, verifieringen, slutdatum för gratisperioden, vilka dataskydd OpenAI lovar (ordagrant, särskilt om FERPA och träning), om elever får använda den. Startpunkter: `help.openai.com/en/articles/12844995`, `openai.com/index/chatgpt-for-teachers/`. Det gamla slutdatumet (juni 2027) får en egen post med verdikt `inaktuellt` — den blir en förbudsrad i Task 5.

- [ ] **Step 4: Nationella avtal.** Estland (Johans exempel) och Grekland (lead), samt varje annat land en primärkälla nämner. Per land: vem som omfattas (lärare, elever, åldrar), vilken plan, sedan när, datavillkor. Primärkälla: OpenAI **och** landets ministerium eller program. Ett land där det inte framgår vad lärare får → verdikt `obelagt`, och prosan säger att det inte tas med (spec §5.1).

- [ ] **Step 5: Skolkonton.** Edu och Business: vad som skiljer datavillkoren från ett privat konto (träning, ägande, administratörens insyn). Hur en läsare ser vilket slags konto hen är inloggad på (spec §6 Del 1: "hur läsaren ser vilken väg hen är på").

- [ ] **Step 6: Data på ett privat konto.** Träning på samtal (inställningens väg och etikett **ordagrant**; inget standardläge påstås utan belägg — spec §2 anti-mål), tillfällig chatt och lagringstid, minnet, export, radering och dess undantag, vad OpenAI säger om försäljning av data. Där källor går emot varandra: verdikt `motstridigt`, båda med datum. Det som bara en inloggad skärm kan avgöra blir en Q-fråga.

- [ ] **Step 7: Åldersgränser och elever.** Minimiålder, föräldrars samtycke, föräldrakontroller, åldersbedömning, och vad OpenAIs villkor säger om elever under 18 på privata konton respektive Edu.

- [ ] **Step 8: Q-listan.** Under `## Frågor till Johans inloggade konto`: varje fråga med exakt klickväg (`Settings → …`) och vad som ska läsas av. Johan har ett Plus-konto. Notera i ingressen att svaren blir förstahandsobservationer — en egen källtyp, ett konto, en plan, okänd historik för inställningarna.

- [ ] **Step 9: Självkontroll.** Gå igenom varje post: har den URL, hämtdatum, metod och ordagrant citat? En post utan citat får verdikt `obelagt` eller blir en Q-fråga. Räkna poster per verdikt och skriv räkningen under `## Poster`.

- [ ] **Step 10: Commit**

```bash
git add -f docs/guide-facts-chatgpt.md
git commit -m "docs(chatgpt): inventeringen del 1 — konton, data och elever

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 3: Inventeringen, del 2 — funktioner, GPTs, EU och Choosewise-sidorna

Spec §5.1 (punkterna Funktionerna, Custom GPTs, Modellnamnen, EU, Choosewise egna sidor) och §7.1.

**Files:**
- Modify: `docs/guide-facts-chatgpt.md`

**Interfaces:**
- Consumes: dokumentets form och verdikt-tokens från Task 2.
- Produces: poster för funktionerna, ett avsnitt `## Del 2-kandidaterna` och fler Q-frågor.

- [ ] **Step 1: Funktionerna.** En post per kandidat: Projects, Canvas, bildgenerering, Study mode ("Study and learn"), Deep research, röst. Reserver: minnet, ChatGPT agent, Record, connectors/appar, plugins. För varje: namnet i gränssnittet i dag (ordagrant), vilka planer som har den, gränser som rör en lärare, och var datan tar vägen.

- [ ] **Step 2: Custom GPTs.** Avstängningens datum, att nya GPTs inte går att skapa, vad som ersätter dem (plugins), vad som följer med vid migrering. Källa: `help.openai.com/articles/20001519`. Är dagens datum före 2026-12-11: posten får verdikt `väntar på omläsning ≥ 2026-12-11` i klartext efter sin token, och läses om i Task 8 om datumet då har passerats. Inaktuella formuleringar (instruktioner för att bygga en GPT, `GPT Store`) får egna poster med verdikt `inaktuellt` — de blir förbudsrader i Task 5.

- [ ] **Step 3: Modellnamnen.** Vad OpenAIs egna sidor säger att Plus ger. Vad modellväljaren visar blir en Q-fråga (källorna kan skilja sig från skärmen — Claude-guidens P04).

- [ ] **Step 4: EU.** Ärv AI Act-värdena som korsreferens ur `docs/guide-facts-claude.md` (P13) och `docs/guide-facts-gemini.md`: artikel 4 (gäller sedan 2025-02-02), `Unacceptable risk` / `Transparency risk` / `Minimal or no risk`, bilaga III-högrisk för utbildning 2027-12-02. Läs **en** primärkälla (EUR-Lex eller kommissionens sida) för att se om något ändrats sedan oktober 2026; notera utfallet. Hämta inte om allt från grunden.

- [ ] **Step 5: Choosewise-sidorna.** Hämta `https://choosewise.education/visual-codes/` och `https://choosewise.education/visual-codes/study/`: statuskod och sidornas egen beskrivning ordagrant. Posten bekräftar att båda är bildkoder och att hänvisningen hör till bildgenereringen (spec §6).

- [ ] **Step 6: `## Del 2-kandidaterna`.** En tabell: funktion, finns på Free/Plus/skolkonto?, en mening om vad den gör för en lärare, inventeringspost. Markera de kandidater som är plan-spärrade, bytt namn eller osäkra — det är innehållsbesluten Johan fattar i grinden (spec §5.5 punkt 4). Föreslå sex, med skäl.

- [ ] **Step 7: Självkontroll** som Task 2 steg 9, för de nya posterna. Uppdatera räkningen per verdikt.

- [ ] **Step 8: Commit**

```bash
git add -f docs/guide-facts-chatgpt.md
git commit -m "docs(chatgpt): inventeringen del 2 — funktioner, GPTs, EU och Choosewise-sidorna

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 4: Skelettet — mallarna, platshållarbilderna, byggarna och PDF:erna

Spec §5.3. Ingen vakt registreras här (det gör Task 5–7); uppgiften levererar filer vakterna sedan kan läsa.

**Files:**
- Create: `_unpublished/exports/chatgpt-print-a4-en.html` (förlaga: `_unpublished/exports/apple-intelligence-print-a4-en.html`)
- Create: `_unpublished/exports/chatgpt-quick-start-en.html` (förlaga: `_unpublished/exports/apple-intelligence-quick-start-en.html`)
- Create: `_unpublished/assets/images/guides/chatgpt/part-1-opener.webp`, `part-2-opener.webp`, `part-3-opener.webp`
- Create: `exports/build-chatgpt-pdf.py` (förlaga: `exports/build-apple-intelligence-pdf.py`)
- Create: `exports/build-chatgpt-quickstart-pdf.py` (förlaga: `exports/build-apple-intelligence-quickstart-pdf.py`)
- Create (renderade): `_unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf`, `chatgpt-quick-start-en.pdf`

**Interfaces:**
- Produces för Task 5–7:
  - Printytan bär ordagrant `ChatGPT for educators` (omslagets h1 + undertitel ger `ChatGPT` / `for educators`, som Gemini) och licensmeningen `You may copy, share, and adapt this material for non-commercial purposes` på sista sidan.
  - Sidordning i guide-PDF:en: 1 omslag, 2 innehållsförteckning, 3 Part 1, 4 Part 2, 5 Part 3, 6 FAQ, 7 About this guide. Förteckningens fem rader: `Part 1 · Get started` (3), `Part 2 · Work smarter` (4), `Part 3 · Data and the rules` (5), `FAQ` (6), `About this guide` (7).
  - Varje sida 3–6 bär en platshållarmening med `CHATGPT-SKELETON` och en egen, unik ankarsträng utan produktnamn: `CHATGPT-SKELETON part one begins here`, `… part two begins here`, `… part three begins here`, `CHATGPT-SKELETON questions begin here`.
  - Byggarens `jobs` har **en** post: `("…/chatgpt-print-a4-en.html", "…/chatgpt-guide-en.pdf", "ChatGPT for educators", "Page")`.
  - Quick starten: två sidor, rubrikraden `CHATGPT QUICK START · FOR EDUCATORS`, sex funktionsrutor och fem uppgifter med `CHATGPT-SKELETON` som platshållartext, varningsrutan, pekaren `CHATGPT-SKELETON pointer to the guide` (utan siffror) och licensraden ur Apples quick start oförändrad.

- [ ] **Step 1: Platshållarbilderna.** Skapa tre webp på exakt 1600 × 893 px i en enfärgad neutral ton ur Blueprint-paletten (läs värdet ur `exports/_guide-print.css`, `--color-surface` eller motsvarande ljusa yta), med Pillow, kvalitet som `scripts/optimize-image.py` använder. Kontroll: `/usr/bin/python3 -c "from PIL import Image; print([Image.open(f'_unpublished/assets/images/guides/chatgpt/part-{n}-opener.webp').size for n in (1,2,3)])"` → `[(1600, 893), (1600, 893), (1600, 893)]`.

- [ ] **Step 2: Printmallen.** Kopiera Apples printmall och behåll: `<head>` med länken till `exports/_guide-print.css` (justerad relativ sökväg om den skiljer), omslaget, innehållsförteckningen, de tre del-öppnarna (`part-opener__number` 01–03, eyebrow `Part N`, titlarna `Get started` / `Work smarter` / `Data and the rules`, lede = platshållarmeningen), `part-opener-image` med `src="../assets/images/guides/chatgpt/part-N-opener.webp"`, FAQ-sidan och avslutningen (bio, signatur, licens). Ta bort all Apple-brödtext. Omslaget: `<h1>ChatGPT</h1>`, `cover__subtitle` = `for educators`, lede = `CHATGPT-SKELETON cover lede`, tre chips `CHATGPT-SKELETON` (ord väljs i runda 2), signaturens datum `December 2026`. Avslutningens signatur: `— Johan Lindström, December 2026`. Bion: kopiera Apples bio ordagrant; den ses över i runda 2. `<title>ChatGPT for educators</title>`.

- [ ] **Step 3: Quick start-mallen.** Kopiera Apples quick start; byt rubrikraden och sidfötterna till ChatGPT (sidfotens titel `ChatGPT Quick Start`), ersätt all Apple-text med platshållarna under Interfaces. Inga siffror följda av `-page` någonstans.

- [ ] **Step 4: Byggarna.** Kopiera Apples två byggare; `jobs` får bara den engelska posten (Interfaces). Behåll `cover_footer`/`standard_footer` och färgvärdena ordagrant. Docstringarna säger "EN only".

- [ ] **Step 5: Rendera**

Run: `/usr/bin/python3 exports/build-chatgpt-pdf.py && /usr/bin/python3 exports/build-chatgpt-quickstart-pdf.py`
Expected: två `Building …`-rader och storlekar i KB, inga `Skipping`.

- [ ] **Step 6: Kontrollera PDF:erna**

```bash
pdfinfo _unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf | grep Pages        # Pages: 7
pdfinfo _unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf | grep Pages  # Pages: 2
/usr/bin/python3 - <<'EOF'
import subprocess, re
t = subprocess.run(["pdftotext","-layout","_unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf","-"],capture_output=True,text=True).stdout.split("\f")[:-1]
print([i+1 for i,p in enumerate(t) if "CHATGPT-SKELETON" not in p])   # bara sidor utan markör: [2, 7] (förteckning, About) — omslaget bär den i chips
print(all("ChatGPT for educators" in re.sub(r"\s+"," ",p) for p in t[1:]))  # True: sidfoten på sidan 2–7
q = subprocess.run(["pdftotext","-layout","_unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf","-"],capture_output=True,text=True).stdout
print(re.findall(r"\d+-page", q))   # []
EOF
grep -c -E "Playfair|'Inter'|\"Inter\"|fonts.googleapis" _unpublished/exports/chatgpt-*.html   # 0 och 0
```

Öppna båda PDF:erna (`open …`) och titta: omslaget ska se ut som Apples med ChatGPT-titeln, platshållarbilderna ska sitta där Apples foton sitter, sidfoten ska läsa `ChatGPT for educators`.

- [ ] **Step 7: Kör sviten.** Expected: noll failed, med ett känt undantag: räknare som räknar filer på disk kan bli röda av att filerna tillkommit (säkert `test_guide_print_css.test_the_glob_finds_every_template`, 42 → 44). Sådant rättas i Task 7, inte här — notera vilka tester och varför. Rött av något annat skäl stoppar uppgiften.

- [ ] **Step 8: Commit**

```bash
git add _unpublished/exports/chatgpt-print-a4-en.html _unpublished/exports/chatgpt-quick-start-en.html \
        _unpublished/assets/images/guides/chatgpt exports/build-chatgpt-pdf.py exports/build-chatgpt-quickstart-pdf.py \
        _unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf _unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf
git commit -m "feat(chatgpt): skelettet — mallar, byggare, platshållarbilder och renderade PDF:er

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 5: Ytkartan, inventeringsregistret och vaktblocket

Spec §4.3, §5.4 (punkten om inventeringens vaktblock).

**Files:**
- Modify: `scripts/tests/surfacecheck.py` (`GUIDE_SURFACES`, ny post sist)
- Modify: `scripts/tests/factinventory.py` (`INVENTORIES`)
- Modify: `scripts/tests/test_guide_surface_consistency.py` (`UNPUBLISHED_GUIDES`)
- Modify: `docs/guide-facts-chatgpt.md` (`## Vaktblocket`)

**Interfaces:**
- Consumes: printytan och dess strängar (Task 4), posterna med verdikt `inaktuellt` (Task 2–3).
- Produces: `surfacecheck.GUIDE_SURFACES["chatgpt"] == {("en", "print"): "_unpublished/exports/chatgpt-print-a4-en.html"}`; `factinventory.INVENTORIES["chatgpt"] == ROOT / "docs" / "guide-facts-chatgpt.md"`; `"chatgpt"` sist i `UNPUBLISHED_GUIDES`.

- [ ] **Step 1: Fyll vaktblocket.** Kommentarhuvud i husets form: vilken yta som läses (bara EP), att QS bevakas av leveransvakten, att varje rad är mätt med vaktens normalisering. Rader:
  - `aktiv`: `O-id | en | ChatGPT for educators | aktiv` och licensmeningen ur Task 4 — mätta på minst en träff i printytan.
  - `borttaget`: en rad per post med verdikt `inaktuellt` (minst det gamla slutdatumet för ChatGPT for Teachers och en GPT-byggformulering), med den kortaste sträng som entydigt bär det inaktuella påståendet — mätt på noll träffar i printytan, och ingen av dem delsträng av en annan förbudsrad.

- [ ] **Step 2: Registrera guiden** i de tre listorna (Interfaces). Kommentaren ovanför posten i `GUIDE_SURFACES`: guiden har bara en printyta (spec §4.3), ingen webbyta byggs, och ytvakten jämför därför bara mot den.

- [ ] **Step 3: Kör filen**

Run: `/usr/bin/python3 -m pytest scripts/tests/test_guide_surface_consistency.py -q -p no:cacheprovider`
Expected: alla PASS, och parametriseringarna har nu en `chatgpt`-variant (`-v | grep chatgpt` visar dem).

- [ ] **Step 4: Bevisa rött i en engångsworktree**, tre prov ett i taget: (a) skriv in en `borttaget`-sträng i printmallen → `test_the_real_forbidden_list_is_absent_from_the_real_surfaces[chatgpt]` röd; (b) stava fel på `aktiv`-raden i vaktblocket → `test_the_real_inventory_parses_and_the_real_surfaces_agree[chatgpt]` röd (`finns_ingenstans`); (c) ta bort `chatgpt` ur `UNPUBLISHED_GUIDES` → `test_every_unpublished_guide_is_in_the_surface_map` röd. Riv worktreen.

- [ ] **Step 5: Kör hela sviten.** Expected: noll failed utöver det som är noterat från Task 4 steg 7.

- [ ] **Step 6: Commit**

```bash
git add scripts/tests/surfacecheck.py scripts/tests/factinventory.py scripts/tests/test_guide_surface_consistency.py
git add -f docs/guide-facts-chatgpt.md
git commit -m "test(chatgpt): guiden i ytkartan, inventeringsregistret och opublicerad-listan

Rödprov: <de tre proven>

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 6: PDF-faciten — `--add` i omfångningen och de tre PDF-registren

Facit (`fixtures/guide-pdf-baseline.json` + kroppstextfacit) kan i dag bara skrivas över, inte utökas: `merge_baseline` vägrar okända nycklar. Två nya PDF:er kräver en väg att **lägga till** nycklar som inte kan användas som en smygomfångning.

**Files:**
- Modify: `scripts/tests/fixtures/capture_guide_baseline.py`
- Modify: `scripts/tests/test_capture_guide_baseline.py` (nya tester; `RECAPTURED_THIS_ROUND`)
- Modify: `scripts/tests/pdf_fingerprint.py` (`UNPUBLISHED_GUIDE_PDFS`)
- Modify: `scripts/tests/pdf_body_text.py` (`PLAYWRIGHT_FOOTERS`, `PAGE_FOOTER_TEMPLATES`)
- Modify: `scripts/tests/test_guide_pdf_font_weights.py` (`CONVERTED_PDFS`)
- Modify (genererade): `scripts/tests/fixtures/guide-pdf-baseline.json` och kroppstextfacit (sökvägen står i `pdf_body_text.BASELINE`)

**Interfaces:**
- Produces: `capture_guide_baseline.add_baseline(existing: dict, additions: dict) -> dict` — returnerar `{**existing, **additions}`; `KeyError` om någon nyckel i `additions` redan finns i `existing`. CLI: `--add REL` (upprepningsbar); vägrar `REL` som inte står i `fp.GUIDE_PDFS` eller som redan står i facit; skriver båda faciten.

- [ ] **Step 1: Skriv de fallerande testerna** i `test_capture_guide_baseline.py`

```python
def test_add_baseline_adds_only_new_keys():
    mod = _module()
    merged = mod.add_baseline({"a.pdf": {"pages": ["x"]}}, {"ny.pdf": {"pages": ["n"]}})
    assert merged == {"a.pdf": {"pages": ["x"]}, "ny.pdf": {"pages": ["n"]}}

def test_add_baseline_refuses_an_existing_key():
    """--add får aldrig bli en --force i förklädnad."""
    mod = _module()
    with pytest.raises(KeyError):
        mod.add_baseline({"a.pdf": {"pages": ["x"]}}, {"a.pdf": {"pages": ["NY"]}})

def test_the_add_flag_refuses_a_path_outside_the_guide_pdfs():
    mod = _module()
    assert mod.main(["--add", "assets/pdfs/finns-inte.pdf"]) != 0
```

- [ ] **Step 2: Kör dem och se dem falla.** Run: `/usr/bin/python3 -m pytest scripts/tests/test_capture_guide_baseline.py -q -p no:cacheprovider -k add` → FAIL (`add_baseline` finns inte).

- [ ] **Step 3: Implementera `add_baseline` och `--add`** i `capture_guide_baseline.py`. `--add` och `--only` får inte kombineras (felmeddelande). Uppdatera modulens docstring med flaggan.

- [ ] **Step 4: Kör testerna.** Expected: PASS.

- [ ] **Step 5: Registrera PDF:erna.**
  - `pdf_fingerprint.UNPUBLISHED_GUIDE_PDFS`: `chatgpt-guide-en.pdf` och `chatgpt-quick-start-en.pdf` i alfabetisk ordning (före `copilot-…`).
  - `pdf_body_text.PLAYWRIGHT_FOOTERS`: `"_unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf": ("ChatGPT for educators", "Page")` med kommentaren `# exports/build-chatgpt-pdf.py jobs[]`.
  - `pdf_body_text.PAGE_FOOTER_TEMPLATES`: quick starten → `_unpublished/exports/chatgpt-quick-start-en.html`.
  - `test_guide_pdf_font_weights.CONVERTED_PDFS`: båda sökvägarna.

- [ ] **Step 6: Lägg till faciten**

Run: `/usr/bin/python3 scripts/tests/fixtures/capture_guide_baseline.py --add _unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf --add _unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf`
Expected: två rader (`7 sidor  3 bilder …` och `2 sidor …`), `facit skrivet: 2 PDF:er`. `git diff --stat scripts/tests/fixtures` visar bara tillägg.

- [ ] **Step 7: Töm och fyll `RECAPTURED_THIS_ROUND`** med de två ChatGPT-sökvägarna, och skriv om kommentaren: listan töms varje runda; den här rundans poster är **nya** nycklar (lades till med `--add`, inte omfångade), och de elva från språkbytet 2026-12-02 är förra rundans.

- [ ] **Step 8: Kör de berörda filerna**

Run: `/usr/bin/python3 -m pytest scripts/tests/test_capture_guide_baseline.py scripts/tests/test_guide_pdf_parity.py scripts/tests/test_guide_pdf_body_text.py scripts/tests/test_guide_pdf_font_weights.py -q -p no:cacheprovider`
Expected: alla PASS.

- [ ] **Step 9: Bevisa rött i en engångsworktree:** (a) ändra en bokstav i skelettets printmall, rendera om → `test_text_is_unchanged[…chatgpt-guide-en.pdf]` röd; (b) kör `--add` på en befintlig nyckel → icke-noll exit och oförändrat facit. Riv worktreen.

- [ ] **Step 10: Commit**

```bash
git add scripts/tests/fixtures/capture_guide_baseline.py scripts/tests/test_capture_guide_baseline.py \
        scripts/tests/pdf_fingerprint.py scripts/tests/pdf_body_text.py scripts/tests/test_guide_pdf_font_weights.py \
        scripts/tests/fixtures
git commit -m "test(chatgpt): --add i facitomfångningen och guidens två PDF:er i facit och PDF-registren

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 7: Leverans-, TOC- och byggarvakterna

Spec §5.4 (förbudslistan, quick startens sidantal, innehållsförteckningen).

**Files:**
- Modify: `scripts/tests/test_guide_delivery.py` (`GUIDE_DELIVERY`, `XFAIL_UNTIL_RERENDERED`, `NO_PAGE_CLAIM`)
- Modify: `scripts/tests/test_guide_toc.py` (`GUIDE_TOC`)
- Modify: `scripts/tests/test_build_scripts.py` (`GUIDE_BUILD_SCRIPT_NAMES`, räknaren `== 11`)
- Modify: `scripts/tests/test_guide_asset_paths.py` (`SCRIPTS`)
- Modify: `scripts/tests/test_guide_print_css.py` (räknaren `== 42` och docstringen)

**Interfaces:**
- Consumes: PDF-sökvägarna (Task 4), `fp.UNPUBLISHED_GUIDE_PDFS` (Task 6), `inaktuellt`-strängarna (Task 5).

- [ ] **Step 1: `GUIDE_DELIVERY["chatgpt"]`**: `pdfs` = de två PDF:erna; `forbidden` = `"CHATGPT-SKELETON"` plus de `borttaget`-strängar från Task 5 som är mätta på noll i båda PDF:erna; `untouched` = `()` (ingen svensk fil). Kommentar: markören står i skelettet med avsikt och gör listan unik för guiden (`test_each_guides_forbidden_list_is_its_own`).

- [ ] **Step 2: `XFAIL_UNTIL_RERENDERED`** = `{("chatgpt", "<guide-pdf>"), ("chatgpt", "<quick-start-pdf>")}`. Ändra xfail-`reason` i `_delivery_cases` till en generell text: `"skelettet bär sin markör tills nästa runda renderar en ren guide"` — den gamla hänvisningen till "Task 13" hör till en avslutad runda.

- [ ] **Step 3: `NO_PAGE_CLAIM["chatgpt"]`** = `"Skelettet i runda 1 påstår inget sidantal. Runda 2 skriver påståendet (med literalen 'Guide', se _PAGE_CLAIM) och stryker posten."`

- [ ] **Step 4: `GUIDE_TOC["chatgpt"]`**: `template` = printmallen, `pdf` = guide-PDF:en, `toc_page: 2`, `anchors` = `{"Part 1 · Get started": "CHATGPT-SKELETON part one begins here", "Part 2 · Work smarter": "CHATGPT-SKELETON part two begins here", "Part 3 · Data and the rules": "CHATGPT-SKELETON part three begins here", "FAQ": "CHATGPT-SKELETON questions begin here", "About this guide": "You may copy, share, and adapt this material for non-commercial purposes"}`. Verifiera varje ankare mot `pdftotext`-utskriften: det ska träffa först på avsnittets sida. Kommentar: ankarna är skelettets och väljs om i runda 2.

- [ ] **Step 5: Byggarlistorna.** `GUIDE_BUILD_SCRIPT_NAMES` + `"build-chatgpt-pdf.py", "build-chatgpt-quickstart-pdf.py"`, räknaren `11` → `13`. `test_guide_asset_paths.SCRIPTS` + samma två namn. `test_guide_print_css`: `42` → `44` och docstringen med `+ ChatGPT-guidens print- och quick start-mall 2026-12-04`.

- [ ] **Step 6: Kör de berörda filerna**

Run: `/usr/bin/python3 -m pytest scripts/tests/test_guide_delivery.py scripts/tests/test_guide_toc.py scripts/tests/test_build_scripts.py scripts/tests/test_guide_asset_paths.py scripts/tests/test_guide_print_css.py -q -p no:cacheprovider -rxX`
Expected: alla PASS utom exakt två `XFAIL` (`chatgpt:chatgpt-guide-en.pdf`, `chatgpt:chatgpt-quick-start-en.pdf`), noll `XPASS`.

- [ ] **Step 7: Bevisa rött i en engångsworktree**, ett i taget: (a) byt en bildsökväg i printmallen till en fil som inte finns → `test_relative_asset_paths_resolve` röd; (b) ändra förteckningens sidnummer för FAQ till 9 → TOC-vakten röd; (c) skriv in `12-page` i quick start-mallen och rendera → `test_every_bare_page_number_in_a_quick_start_is_accounted_for[chatgpt]` röd; (d) ta bort markören ur en PDF-mall och rendera om → det strikta xfail-testet blir `XPASS` = rött; (e) lägg `#1B2733` i `build-chatgpt-pdf.py` → `test_no_old_palette_in_build_scripts` röd. Riv worktreen.

- [ ] **Step 8: Kör hela sviten.** Expected: noll failed, exakt två xfailed mer än utgångsläget, noll xpassed.

- [ ] **Step 9: Commit**

```bash
git add scripts/tests/test_guide_delivery.py scripts/tests/test_guide_toc.py scripts/tests/test_build_scripts.py \
        scripts/tests/test_guide_asset_paths.py scripts/tests/test_guide_print_css.py
git commit -m "test(chatgpt): leverans-, TOC- och byggarvakterna — skelettet hålls tillbaka av sin markör

Rödprov: <de fem proven>

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
```

---

### Task 8: Slutkontrollen och grindrapporten

Spec §5.5, §5.6, §7.1.

**Files:**
- Create: `docs/chatgpt-runda-1-grind.md` (svenska, för Johan)
- Modify (vid behov): `docs/guide-facts-chatgpt.md` (GPT-posten, om 2026-12-11 har passerats)

- [ ] **Step 1: GPT-datumet.** Är dagens datum 2026-12-11 eller senare: läs om `help.openai.com/articles/20001519` ordagrant, uppdatera posten och dess verdikt. Annars: posten står som `väntar på omläsning` och grindrapporten säger att runda 2 börjar med omläsningen.

- [ ] **Step 2: Sviten i en orörd utcheckning av HEAD**

```bash
git worktree add --detach .worktrees/verify HEAD
cd .worktrees/verify && /usr/bin/python3 -m pytest scripts/tests -q -p no:cacheprovider --deselect scripts/tests/test_prompt_pdf_parity.py -rxX; cd -
git worktree remove --force .worktrees/verify
```
Expected: noll failed, två xfailed mer än utgångsläget, noll xpassed.

- [ ] **Step 3: Filsvepet**

Run: `git diff --name-only $(git merge-base origin/main HEAD)..HEAD | grep -v -E '^(_unpublished/|docs/|scripts/|exports/)'`
Expected: ingen utskrift.

- [ ] **Step 4: Grindrapporten** `docs/chatgpt-runda-1-grind.md`, på naturlig svenska, i den här ordningen:
  1. Vad runda 1 gjorde, i tre meningar.
  2. **Inventeringen**: räkningen per verdikt, och varje post med `motstridigt`, `obelagt` eller `inaktuellt` med en rad om vad det betyder för guiden.
  3. **Q-listan** att besvara inloggad på Plus-kontot, ordagrant ur inventeringen.
  4. **Sidkartan**: ungefär 25 sidor, en rad per sida — sidnummer, vad sidan bär, inventeringspost(er) — enligt spec §6 (Del 1 med tre vägar till ett konto inklusive nationella avtal; Del 2 med sex funktioner och Choosewise-rutan vid bildgenereringen; Del 3 med träning, elevdata, en sida om elevers användning, AI Act och tre saker att kontrollera; FAQ; About). Varje sida har en ägare: den post den vilar på.
  5. **Besluten Johan fattar**: vilka sex funktioner (ur `## Del 2-kandidaterna`), vilka länder med nationella avtal som tas med, och varje annat innehållsbeslut inventeringen tvingat fram.
  6. Det runda 2 börjar med (GPT-omläsningen om den väntar; fotona; spec §7.2 om mer än två veckor går).

- [ ] **Step 5: Commit och PR**

```bash
git add -f docs/chatgpt-runda-1-grind.md docs/guide-facts-chatgpt.md
git commit -m "docs(chatgpt): grindrapporten för runda 1

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>"
git push -u origin feat/chatgpt-guide-runda-1
gh pr create --title "ChatGPT-guiden runda 1: inventering, skelett och vakter" --body "<sammanfattning; lista över rödproven; svitens siffror; länk till grindrapporten>

🤖 Generated with [Claude Code](https://claude.com/claude-code)"
```

PR:en mergas **inte** av agenten — Johan mergar när han skrivit det.

- [ ] **Step 6: Lämna över.** Öppna grindrapporten och inventeringen för Johan (`open docs/chatgpt-runda-1-grind.md`) och de två skelett-PDF:erna. Planen för runda 2 skrivs först när Johan har svarat på grindrapporten.
