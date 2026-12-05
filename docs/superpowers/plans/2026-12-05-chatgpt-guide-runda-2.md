# ChatGPT-guiden, runda 2: skriv, rendera och granska

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Skriv `ChatGPT for educators` (cirka 25 sidor) och dess quick start (2 sidor) ur inventeringen, lägg in tre godkända foton, rendera om, töm skelettets tillfälliga register och lämna en guide som klarar hela sviten utan xfail till Johans redaktionella pass.

**Architecture:** Skelettet från runda 1 fylls sida för sida efter sidkartan i grindrapporten (`docs/chatgpt-runda-1-grind.md` §4), med ändringarna i specens §9. Varje sakuppgift kommer ur en post i `docs/guide-facts-chatgpt.md`, och varje etikett i gränssnittet skrivs som Johan läste av den på engelska (Q14). Vaktblocket får en `aktiv`-rad för varje etikett guiden trycker och en `borttaget`-rad för varje beslut som förbjuder något. Omrenderingen sist sätter sidantal, innehållsförteckning, ankare och facit.

**Tech Stack:** HTML/CSS-mallar (`exports/_guide-print.css`, Blueprint-tokens), Playwright (Chromium) + pypdf, pytest-sviten i `scripts/tests/`, `pdftotext`/`pdftoppm`/`pdffonts`, `scripts/optimize-image.py`.

**Spec:** `docs/superpowers/specs/2026-12-04-chatgpt-guide-design.md`. **§9 (2026-12-05) går före §3, §5.1 och §6.** Läs §6, §7 och §9 före varje uppgift. Grindrapporten §4 (sidkartan) och §5 (besluten) hör till underlaget. Där plan och spec verkar säga olika gäller specen, och avvikelsen rapporteras.

## Förutsättningar (före körningen, med Johan)

1. **PR #113 är mergad av Johan.** Runda 2 får egen gren och egen PR (spec §4.2). Grenen `feat/chatgpt-guide-runda-2` skapas från `main` i worktreen `.worktrees/chatgpt-guide-runda-2`. Är #113 inte mergad: starta inte.
2. **Datum.** Körningen börjar **2026-12-11 eller senare**, eftersom Task 1 läser om posterna om custom GPTs och röstlägen (spec §7.1). Börjar den efter **2026-12-19** läses även planerna, priserna och funktionerna om (spec §7.2; runda 1 blev klar 2026-12-05).
3. **Tre foton är godkända av Johan** och ligger som PNG i `~/Projekt/higgsfield-genereringar/bilder/chatgpt-guide/` (Task 0). Utan godkända foton startar körningen inte.

### Task 0 (med Johan, före körningen): fotona

Inte en SDD-uppgift: den kräver Johans val. Den kan göras före 2026-12-11.

- **Motiv:** foto 1 *Get started* (det första tysta ögonblicket med ett nytt konto), foto 2 *Work smarter* (förberedelse mitt i veckan), foto 3 *Data and the rules* (diskretion, något som låses eller läggs undan). Utgå från systerguidernas promptar i `docs/internal/image-prompts.md` (rad 51–105) och deras gemensamma stilblock. Kraven, ordagrant ur specen: inga skärmar med ChatGPT:s eller OpenAIs gränssnitt, inga logotyper, ingen läsbar text, mörka skärmar. Premiumkvalitet utan AI-slarv (minnet `feedback_visuals_no_ai_slop`).
- **Beskärningen:** `.part-opener-image` visar bilden som ett lågt band på ungefär 170 × 38 mm (`object-fit: cover`). Motivet måste ligga i bildens mittband.
- **Leverantör, i Johans ordning:** OpenArt först om månadens krediter räcker (`openart account`, `openart model cost`). OpenArt CLI gör bara 1:1, så 16:9 går annars till den billigaste av Tein, kie.ai och fal.ai som har exakt rätt modell. Byt aldrig modell för att spara pengar. Kontrollera bildförhållandet på resultatet (Tein godtar ett ogiltigt format och levererar 1:1). Säg vilket val som görs och varför.
- **Grind:** visa kandidaterna för Johan (öppna mappen i Finder). Han väljer en per del.

## Global Constraints

- Arbetskatalog `.worktrees/chatgpt-guide-runda-2`, gren `feat/chatgpt-guide-runda-2`. Kör allt därifrån.
- Interpreter: **`/usr/bin/python3`**. Sviten: `/usr/bin/python3 -m pytest scripts/tests -q -p no:cacheprovider --deselect scripts/tests/test_prompt_pdf_parity.py`.
- Rendera: `/usr/bin/python3 exports/build-chatgpt-pdf.py` och `/usr/bin/python3 exports/build-chatgpt-quickstart-pdf.py`. Byggarna står inte i `exports/build-guide-pdfs.py`, och det ska de inte heller göra.
- Titeln, ordagrant och oförändrad: `ChatGPT for educators` (HTML, byggarens `jobs`, `scripts/tests/pdf_body_text.py` `PLAYWRIGHT_FOOTERS`).
- Språk: **amerikansk engelska** (students, math, -ize). Noll `Swedish`, `Sweden`, `IMY`. Röst: som Copilot- och Apple-guiden, en erfaren kollega som skriver direkt och praktiskt till en lärare eller rektor, utan säljspråk och utan förbehåll som inte står i inventeringen.
- **Varje sakuppgift har en post** i `docs/guide-facts-chatgpt.md`. En post som inte bär `belagt` skrivs bara i den form dess verdikt tillåter. En ny uppgift kräver en ny post, läst ordagrant med metod och datum (rå HTML med `curl -sL` och lokal extrahering; svarar sidan 403 eller tomt, Playwright och `document.body.innerText`). Ingen uppgift kommer ur en sammanfattande hämtning.
- **Johans beslut (spec §9.2) binder:**
  - Del 2 = Projects, Images, Study mode, Deep research, Voice, Memory.
  - Länderna är Estland och Kazakstan. Grekland och Slovakien nämns bara som exempel.
  - "free through June 2028", bara i USA.
  - Träningen beskrivs som på som standard *enligt OpenAI*, och läsaren uppmanas att kontrollera sitt reglage.
  - Inga belopp, inga modellnamn.
  - "Study codes" med gement c.
  - Ingen bio.
- **Etiketterna, ordagrant som Q14 läste av dem** (spec §9.3):
  - "Improve the model for everyone", "Data controls", "Export data", "Delete all chats", "Delete account", "Plan", "Parental controls", "Personalization", "Enable memory", "Memory summary", "Manage", "Temporary chat";
  - + → "Create image", "Deep research", "Work in a project";
  - "@study" → "Study";
  - nivåerna "Instant", "Medium" och "High".

  En etikett som inte finns i inventeringen trycks inte.
- **Skrivs aldrig:**
  - att en tillfällig chatt inte använder minnet;
  - "Include your audio recordings";
  - "Study and learn";
  - modellnamn eller versionsnummer;
  - belopp;
  - "June 2027";
  - en instruktion att bygga eller publicera en GPT.
- Mallvakterna gäller (`scripts/tests/test_guide_print_css.py`): inga hex-färger, `font-weight` bara 300/400/500/normal (även inline), inga Google Fonts, ingen Playfair, Fraunces, Work Sans eller Inter. Kontrollera `pdffonts` efter varje rendering: ingen `SemiBold|Bold|Black|Heavy`.
- **HTML-kommentarerna är till för en nybörjare** (CLAUDE.md §4). Varje sida behåller eller får sin bannerkommentar (`<!-- ════ PAGE N — … ════ -->`). Kommentaren säger vad sidan gör och vad som ändras, inte vad varje rad gör. Skelettets ord "placeholder" försvinner ur kommentarerna när sidan skrivs.
- **Mät sidan:** rendera efter varje del. Antalet PDF-sidor ska vara lika med antalet `<div class="page` i mallen. Fler PDF-sidor betyder att text har flutit över.
- **PDF:erna committas först i Task 9.** I Tasks 2–8 renderas de bara för att mätas. Efter mätningen återställs de med `git restore _unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf _unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf`, som Apple-rundans svenska PDF. Då står facit, ankarna och leveransvaktens strikta xfail kvar mot skelettet, och **hela sviten är grön efter varje commit**. Varje skrivuppgift slutar med hela sviten.
- Bara `_unpublished/`, `docs/`, `scripts/` och `exports/` får ändras. `docs/` läggs till med `git add -f`.
- Inga kontouppgifter om Johan, och inga skärmbilder från hans konto, i repot eller i förfrågningar till externa tjänster.
- Varje commit-meddelande slutar med `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- **Vakter bevisas röda i en engångsworktree:** `git worktree add --detach .worktrees/redproof HEAD`, bryt, kör, notera, `git worktree remove --force .worktrees/redproof`. Aldrig bar `git stash`, aldrig `git checkout -- <fil>` för att återställa ett vaktprov.

## Review Focus

1. **En etikett i guiden skiljer sig från Johans skärm.** Det kan vara dokumentationens ordalydelse, svenska eller "Study and learn". Tasks 2–5 lägger en `aktiv`-rad i vaktblocket för varje etikett de trycker, och `test_the_real_inventory_parses_and_the_real_surfaces_agree` bär den.
2. **En tillfällig chatt beskrivs som fri från minnet, eller "Delete all chats" förväxlas med att radera kontot.** Task 2 lägger `aktiv`-raden `can reference memory, plugins, and custom instructions`, och Task 4 lägger `Delete account`. Helgranskningen (Task 11) läser båda ställena.
3. **Text flyter över en sida och flyttar sidnumren, eller en ruta delas av en sidbrytning.** Varje skrivuppgift och Task 9 jämför antalet PDF-sidor med antalet `div.page`. Task 9 tittar på varje sida med `pdftoppm`.
4. **Quick starten och guiden säger olika om de sex funktionerna eller de två adresserna.** Quick starten står utanför ytvakten (spec §4.3). Task 6 skriver `scripts/tests/test_chatgpt_quick_start.py`.
5. **En uppgift som gäller vid ett datum skrivs som om den alltid gäller.** Det gäller Teachers till juni 2028, Estlands avtal till februari 2027, röstlägena, pensioneringen av GPTs och förbud 9 i AI Act. Varje sådan mening bär sitt datum ("as of …" eller ett datum i texten). Task 2 lägger `aktiv`-raden `free through June 2028`, och Task 11 går igenom listan.

---

## Sidkartan

Grindrapporten §4 (25 sidor, ägarposter per sida) är layouten, med de här ändringarna efter grinden:

| sida | ändring |
|---|---|
| 4 | Läsaren ser sin väg i profilmenyn: namnet med planen under (till exempel "Plus"). Settings → Account har raden "Plan" ("The plan for your current workspace"). |
| 9 | "Improve the model for everyone" (Settings → Data controls), "Enable memory" (Settings → Personalization) och "Temporary chat", som kan använda minnet. Ingen rad om ljudklipp. |
| 11 | Rutan om custom GPTs skrivs ur omläsningen i Task 1: hur det blev, inte vad som var planerat. |
| 16 | Minnet: "Enable memory", "Memory summary" → "Manage", raden om sökfrågor till Bing, och varningen om känsliga uppgifter (O36, O55). |
| 22 | AI Act: förbuden sedan 2 februari 2025 **och förbud 9 sedan 2 december 2026** (ny post O75, Task 1). |
| 25 | Om guiden: citatet, signaturen och licensen. Ingen bio. |

Öppnarsidorna (3, 10, 18) får brödtext efter fotot om det ryms, som i Apple.

---

### Task 1: Omläsningen, förbud 9 och inventeringens nya kolumner

**Files:**
- Modify: `docs/guide-facts-chatgpt.md`

**Interfaces:**
- Produces:
  - posttabellerna har kolumnerna `| id | påstående | ämne | EP | QS | källa (URL, hämtad datum, metod) | ordagrant citat | verdikt |`, med `—` i EP och QS tills texten skrivs;
  - post `O75` finns;
  - vaktblocket bär de nya `borttaget`-raderna nedan.

- [ ] **Step 1:** Kontrollera datumet (`date +%F` ≥ 2026-12-11). Är det tidigare: stoppa och rapportera.
- [ ] **Step 2:** Läs om O54, O62, O63, O64 och O67 ordagrant ur sina källor (metoden i Global Constraints). Skriv utfallet i varje verdiktcell med datum: vad som gäller nu, inte vad som var planerat. Stryk "väntar på omläsning ≥ 2026-12-11". Har röstartikeln ändrat hur röstläget startas eller vad det heter, skriv det ordagrant i O54.
- [ ] **Step 3:** Lägg till **O75** i avsnittet om EU AI Act: förbud 9 (AI som skapar sexuellt innehåll utan samtycke eller övergreppsmaterial) gäller sedan 2026-12-02. Källan är kommissionens sida, samma som O70:s. Läs den ordagrant; grindrapporten §7 citerar "applicable from 02 December 2026". Ge verdikt.
- [ ] **Step 4 (bara om datumet är efter 2026-12-19):** läs om O01–O07 och O48–O54 och notera varje ändring (spec §7.2).
- [ ] **Step 5:** Lägg kolumnerna `EP` och `QS` efter `ämne` i varje posttabell, med `—` på varje rad. Skriv i huvudet hur de mäts: antal förekomster av postens nyckelfras i guidens respektive quick startens text, normaliserad med `surfacecheck.normalise` (som i Apple-inventeringen, rad 134).
- [ ] **Step 6:** Lägg de här raderna i vaktblocket, med en kommentarrad som säger att de kommer ur Johans beslut 2026-12-05:

```
O02 | en | $ | borttaget
O68 | en | GPT-6 | borttaget
O69 | en | GPT-5 | borttaget
O32 | en | Include your audio recordings | borttaget
O73 | en | Study Codes | borttaget
```

- [ ] **Step 7:** Kör `/usr/bin/python3 -m pytest scripts/tests/test_factinventory.py scripts/tests/test_guide_surface_consistency.py -q -p no:cacheprovider`. Förväntat: PASS.
- [ ] **Step 8:** Räkna om verdiktfördelningen i `## Poster` ur varje cells första token, och skriv in den nya fördelningen.
- [ ] **Step 9: Commit.** `git add -f docs/guide-facts-chatgpt.md`, med meddelandet `docs(chatgpt): omläsningen efter 2026-12-11, förbud 9 och förekomstkolumnerna`.

### Task 2: Del 1, Get started (sidorna 3–9)

**Files:**
- Modify: `_unpublished/exports/chatgpt-print-a4-en.html` (sidorna 3–9; skelettets sida 3 blir öppnaren, och nya `div.page` läggs efter den)
- Modify: `docs/guide-facts-chatgpt.md` (EP-kolumnen för använda poster, och vaktblocket)

**Interfaces:**
- Consumes: sidkartan, posterna O01–O18, O25–O30, O34–O36 och O41.
- Produces: öppnarens lede ersätter `CHATGPT-SKELETON part one begins here`. Ankaret för "Part 1 · Get started" i `scripts/tests/test_guide_toc.py` sätts i Task 9.

- [ ] **Step 1:** Lägg `aktiv`-raderna i vaktblocket. Kör ytvakten och se den bli **röd** med `finns_ingenstans` för varje ny rad.

```
O10 | en | free through June 2028 | aktiv
O15 | en | Estonia | aktiv
O17 | en | Kazakhstan | aktiv
O29 | en | Improve the model for everyone | aktiv
O34 | en | Temporary chat | aktiv
O35 | en | can reference memory, plugins, and custom instructions | aktiv
O36 | en | Enable memory | aktiv
```

- [ ] **Step 2:** Skriv sidorna 3–9 enligt sidkartan och dess ändringar för sidorna 4 och 9. Sidan 9 citerar skärmens mening om den tillfälliga chatten ordagrant ("This chat can reference memory, plugins, and custom instructions, but it won’t appear in your history"). Följ mönstren i Apple-guiden: öppnaren (rad 609–626), `feature-card`, `processing-callout` för raden om vart datan tar vägen och `ol.steps` för klickvägar. Väg 3 (nationella avtal) skrivs så att den inte blir fel när ett land tillkommer. Den som inte hittar sitt land får frågan att ställa till sin skola. Estlands och Teachers-planens datum står i texten.
- [ ] **Step 3:** Rendera guiden. Kontrollera att antalet PDF-sidor är lika med antalet `<div class="page` i mallen (`grep -c '<div class="page' _unpublished/exports/chatgpt-print-a4-en.html`). Kör `pdffonts` och titta på de nya sidorna (`pdftoppm -png -r 110`). Återställ sedan PDF:erna (Global Constraints).
- [ ] **Step 4:** Fyll EP-kolumnen för varje post sidorna använder. Kör hela sviten. Förväntat: 0 failed. Ytvakten är nu grön för de nya raderna.
- [ ] **Step 5: Commit** (mall och inventering; PDF:erna är återställda). Meddelande: `feat(chatgpt): Del 1, de tre vägarna till ett konto och de första inställningarna`.

### Task 3: Del 2, Work smarter (sidorna 10–17)

**Files:**
- Modify: `_unpublished/exports/chatgpt-print-a4-en.html`
- Modify: `docs/guide-facts-chatgpt.md`

**Interfaces:**
- Consumes: posterna O48, O50, O51, O53, O54, O55, O36, O62–O64 och O73, alla efter Task 1.
- Produces: de sex funktionerna heter i guidens rubriker **Projects, Images, Study mode, Deep research, Voice, Memory** (Task 6 vaktar samma namn). Öppnarens lede ersätter `CHATGPT-SKELETON part two begins here`.

- [ ] **Step 1:** Lägg `aktiv`-raderna och se dem röda:

```
O48 | en | Work in a project | aktiv
O50 | en | Create image | aktiv
O51 | en | @study | aktiv
O53 | en | Deep research | aktiv
O36 | en | Memory summary | aktiv
O73 | en | choosewise.education/visual-codes/ | aktiv
O73 | en | choosewise.education/visual-codes/study/ | aktiv
O73 | en | Study codes | aktiv
```

- [ ] **Step 2:** Skriv sidorna 10–17. Varje funktion får vad den gör, klassrumsexempel, en `processing-callout` om vart datan tar vägen och ett sätt att börja med de avlästa etiketterna.
  - **Images:** Choosewise-rutan (klassen `sidenote` med `sidenote__title`) med Visual codes och Study codes och de två adresserna i klartext.
  - **Deep research:** förbehållet att den inte finns i alla länder står i funktionens egen löptext.
  - **Voice:** skrivs om läget Live efter omläsningen i Task 1.
  - **Projects:** rutan om custom GPTs berättar hur det blev, efter omläsningen. Den innehåller inga av de förbjudna strängarna (`build your own GPT`, `publish it to the GPT Store`, `September 25, 2026`, `February 11, 2027`).
  - **Sidan 17:** överblicken funktion för funktion, på ett eget konto och på ett skolkonto.
- [ ] **Step 3:** Rendera och mät som i Task 2 steg 3, och återställ PDF:erna.
- [ ] **Step 4:** Fyll EP-kolumnen. Kör hela sviten. Förväntat: 0 failed.
- [ ] **Step 5: Commit.** Meddelande: `feat(chatgpt): Del 2, de sex funktionerna och Choosewise-rutan`.

### Task 4: Del 3, Data and the rules (sidorna 18–23)

**Files:**
- Modify: `_unpublished/exports/chatgpt-print-a4-en.html`
- Modify: `docs/guide-facts-chatgpt.md`

**Interfaces:**
- Consumes: posterna O12, O25–O47 och O70–O72 samt O75.
- Produces: öppnarens lede ersätter `CHATGPT-SKELETON part three begins here`. Rutans rubrik är ordagrant `Three things to check where you work`.

- [ ] **Step 1:** Lägg `aktiv`-raderna och se dem röda:

```
O37 | en | Export data | aktiv
O39 | en | Delete account | aktiv
O45 | en | Parental controls | aktiv
O00 | en | AI lessons for students | aktiv
O71 | en | Unacceptable risk | aktiv
O00 | en | Three things to check where you work | aktiv
```

- [ ] **Step 2:** Skriv sidorna 18–23 enligt sidkartan.
  - **Träningen:** på som standard *enligt OpenAI* med källan (O30), och uppmaningen att kontrollera det egna reglaget.
  - **Tummen upp eller ned** kan skicka samtalet till träning (O31).
  - **Radering:** "Delete account" under Settings → Account skiljs från "Delete all chats" under Data controls (O39).
  - **Elevdata:** avidentifiera innan något skrivs in.
  - **Elevernas egen användning,** på en sida: hänvisningen till kurserna 09–10 *AI lessons for students* vid namn och utan adress.
  - **AI Act:** O70–O72 och O75. Ingen mening får säga att alla förbud gäller sedan 2025.
  - **Rutan om de tre sakerna:** vilket konto läsaren har, vem som kan läsa det hen skriver och vad som gäller för eleverna.
- [ ] **Step 3:** Rendera och mät som i Task 2 steg 3, och återställ PDF:erna.
- [ ] **Step 4:** Fyll EP-kolumnen. Kör hela sviten. Förväntat: 0 failed.
- [ ] **Step 5: Commit.** Meddelande: `feat(chatgpt): Del 3, data, elever och AI Act`.

### Task 5: FAQ (sidan 24)

**Files:**
- Modify: `_unpublished/exports/chatgpt-print-a4-en.html` (skelettets FAQ-sida), `docs/guide-facts-chatgpt.md`

**Interfaces:**
- Produces: FAQ-ledet ersätter `CHATGPT-SKELETON questions begin here`. Antalet frågor i ledet ("N questions …") är lika med antalet `faq-item`.

- [ ] **Step 1:** Skriv 8–10 frågor i Apples `faq-grid`-mönster (Apple rad 1163–1245). Varje svar vilar på sin post, till exempel:
  - om det finns en gratis lärarversion (O08, O10);
  - om raderat är raderat (O38, O40);
  - om man fortfarande kan bygga en GPT (O63; svaret instruerar inte, se O66);
  - vilken nivå man ska välja (O68: resonemangsnivån, inga modellnamn).
- [ ] **Step 2:** Kontrollera att antalet frågor stämmer: `grep -c 'class="faq-item"'` är lika med talet i ledet. Rendera och mät som i Task 2 steg 3, och återställ PDF:erna. Fyll EP-kolumnen och kör hela sviten.
- [ ] **Step 3: Commit.** Meddelande: `feat(chatgpt): FAQ`.

### Task 6: Omslaget, avslutningen och quick starten

**Files:**
- Modify: `_unpublished/exports/chatgpt-print-a4-en.html` (sidorna 1 och 25)
- Modify: `_unpublished/exports/chatgpt-quick-start-en.html`
- Create: `scripts/tests/test_chatgpt_quick_start.py`
- Modify: `docs/guide-facts-chatgpt.md` (QS-kolumnen)

**Interfaces:**
- Consumes: de sex namnen från Task 3.
- Produces: `visible_text(path: Path) -> str` i testfilen (synlig text, normaliserad som ytvakten). Pekaren i quick starten skrivs **utan tal** men så att `<N>-page` kan skjutas in före `<em>ChatGPT Guide</em>` i Task 9. Ordet `Guide` med versalt G ska stå inom 60 tecken efter talet (`_PAGE_CLAIM`).

- [ ] **Step 1: Skriv testet** `scripts/tests/test_chatgpt_quick_start.py`. Det läser båda mallarnas synliga text genom samma väg som `surfacecheck.read_surfaces` (taggar bort, `<style>`/`<script>` bort, `surfacecheck.normalise`), inte rå HTML.

```python
SIX = ("Projects", "Images", "Study mode", "Deep research", "Voice", "Memory")
ADDRESSES = ("choosewise.education/visual-codes/", "choosewise.education/visual-codes/study/")

@pytest.mark.parametrize("surface", [EP, QS], ids=["guide", "quick-start"])
@pytest.mark.parametrize("needle", SIX + ADDRESSES)
def test_chatgpts_guide_and_quick_start_carry_the_six_features_and_both_addresses(surface, needle):
    assert needle in visible_text(surface)

def test_chatgpts_quick_start_carries_no_skeleton_marker():
    assert "CHATGPT-SKELETON" not in QS.read_text(encoding="utf-8")
```

- [ ] **Step 2:** Kör testet. Förväntat: FAIL för quick starten (skelettet).
- [ ] **Step 3: Omslaget och avslutningen.**
  - **Omslaget:** ledet, och tre ordpiller valda ur de sex.
  - **Datumstämpeln:** månaden för den slutliga renderingen, på båda ställena (`cover__attr` och `closing__signature`).
  - **Avslutningen:** en `closing__quote` i guidens röst (en mening som Johan tar ställning till i sitt pass), signaturen och licensen. Ingen bio och ingen `closing__made-with`.
- [ ] **Step 4: Quick starten** (Apples quick start som mönster).
  - **Sidan 1:** de sex funktionerna med samma namn som i guiden, en mening var.
  - **Sidan 2:** fem uppgifter att prova i dag, och varningsrutan: vilket konto, avidentifiera elevdata, kontrollera de lokala reglerna. Därefter en rad om Visual codes och Study codes med de två adresserna, pekaren utan tal och licensraden.
  - **Inga andra `\d+-page`-uttryck.** Skriv "five-page" med ord om det behövs.
- [ ] **Step 5:** Rendera båda PDF:erna och mät som i Task 2 steg 3. Kontrollera med `pdftotext` att ingen av dem bär `CHATGPT-SKELETON`. Återställ PDF:erna. Kör hela sviten. Förväntat: 0 failed, det nya testet PASS och de två strikta xfail kvar, eftersom de återställda PDF:erna är skelettet.
- [ ] **Step 6:** Fyll QS-kolumnen i inventeringen.
- [ ] **Step 7: Commit.** Meddelande: `feat(chatgpt): omslaget, avslutningen och quick starten, med vakt för de sex och adresserna`.

### Task 7: Fotona

**Files:**
- Modify: `_unpublished/assets/images/guides/chatgpt/part-{1,2,3}-opener.webp` (samma namn, ersätter platshållarna)
- Modify: `_unpublished/exports/chatgpt-print-a4-en.html` (de tre bildkommentarerna)

- [ ] **Step 1:** Optimera de godkända PNG-filerna. Kör `/usr/bin/python3 scripts/optimize-image.py <png> --width 1600` (WebP q82) och flytta resultatet till sökvägarna ovan. Kontrollera med PIL: bredd 1600, höjd 893–900, RGB, filstorlek 60–200 KB.
- [ ] **Step 2:** Byt bildkommentarerna ("Placeholder image; …") mot en mening om vad fotot visar och var det kommer ifrån. `alt=""` står kvar (dekorativt, som i systerguiderna).
- [ ] **Step 3:** Rendera guiden. Titta på sidorna 3, 10 och 18 (`pdftoppm -png -r 110 -f N -l N`). Motivet ska synas i bandet, inte beskäras bort. Återställ PDF:erna och kör hela sviten.
- [ ] **Step 4: Commit.** Meddelande: `feat(chatgpt): tre foton till del-öppnarna`.

### Task 8: Inventeringens slutkontroll

**Files:**
- Modify: `docs/guide-facts-chatgpt.md`

- [ ] **Step 1:** Räkna om EP- och QS-kolumnerna maskinellt ur mallarnas normaliserade text (`surfacecheck.normalise`), post för post. En post som guiden använder men som visar `—` är ett fel i texten eller i nyckelfrasen.
- [ ] **Step 2:** Läs guiden mening för mening mot posterna. Varje sakpåstående ska ha en post, och varje post som inte är `belagt` ska stå i den form verdiktet tillåter. Lista avvikelserna och rätta dem i mallen.
- [ ] **Step 3:** Skriv om huvudet. Stycket "Ingen av dem har brödtext ännu …" ska beskriva den skrivna guiden. Räkna om verdiktfördelningen, och skriv statusraden med datum.
- [ ] **Step 4:** Kör ytvakten och det nya testet. **Commit.** Meddelande: `docs(chatgpt): inventeringens slutkontroll`.

### Task 9: Omrenderingen: sidantal, innehållsförteckning, ankare och facit

**Files:**
- Modify: `_unpublished/exports/chatgpt-print-a4-en.html` (`toc__page`), `_unpublished/exports/chatgpt-quick-start-en.html` (pekaren)
- Modify: `scripts/tests/test_guide_toc.py` (`GUIDE_TOC["chatgpt"]["anchors"]`, kommentaren om skelettet)
- Modify: `scripts/tests/test_guide_delivery.py` (`XFAIL_UNTIL_RERENDERED` och `NO_PAGE_CLAIM`: chatgpt-posterna stryks)
- Modify: `scripts/tests/test_capture_guide_baseline.py` (kommentaren vid `RECAPTURED_THIS_ROUND`)
- Modify: `scripts/tests/fixtures/guide-pdf-baseline.json`, `scripts/tests/fixtures/guide-pdf-body-baseline.json`
- Modify: båda PDF:erna

Ordningen är tvingande (facittesterna är röda mellan rendering och omfångning):

- [ ] **Step 1:** Rendera båda. Mät sidorna med `fp.pages(fp.extract(...))` (Apple-planen Task 13 steg 2). Ingen sida utom omslaget får ha under 400 tecken, och antalet PDF-sidor ska vara lika med antalet `div.page`. Titta på varje sida (`pdftoppm -png -r 110`): ingen ruta delad av en sidbrytning, ingen text utanför sidan.
- [ ] **Step 2:** Sätt `toc__page` för de fem raderna efter den renderade PDF:en.
- [ ] **Step 3:** Välj nya ankare ur `pdftotext -layout` för "Part 1 · Get started", "Part 2 · Work smarter", "Part 3 · Data and the rules" och "FAQ". Ankarna ska vara fria från produktnamn, pris och datum och stå på rätt sida. "About this guide" behåller licensmeningen. Stryk kommentaren om skelettet i `GUIDE_TOC["chatgpt"]`. Verifiera med Apple-planens snutt (Task 13 steg 4) med `'chatgpt'`. Förväntat: `OK` på alla fem.
- [ ] **Step 4:** Skjut in `<N>-page` i quick startens pekare, där N är guidens faktiska sidantal utan avslutande tom post. Rendera om quick starten.
- [ ] **Step 5:** Töm chatgpt-posterna i `XFAIL_UNTIL_RERENDERED` (blir mängden tom: `set()`, och kommentaren om skelettet stryks). Stryk `NO_PAGE_CLAIM["chatgpt"]`.
- [ ] **Step 6:** Kontrollera att datumstämpeln är renderingsmånaden: `grep -c "<Månad År>" _unpublished/exports/chatgpt-print-a4-en.html` ger 2, och ingen annan månad står där.
- [ ] **Step 7:** Läs sidfoten manuellt (spec §7.4). Kontrollera `grep -n -A3 "^jobs" exports/build-chatgpt-pdf.py` mot `PLAYWRIGHT_FOOTERS`. Kör `pdffonts` på båda PDF:erna.
- [ ] **Step 8:** Omfånga facit, aldrig `--force`:

```bash
/usr/bin/python3 scripts/tests/fixtures/capture_guide_baseline.py \
  --only _unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf \
  --only _unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf
```

  Skriv om kommentaren vid `RECAPTURED_THIS_ROUND` till "omfångade med `--only` i runda 2". Listan behåller de två PDF:erna.
- [ ] **Step 9:** Kör hela sviten. Förväntat: 0 failed och 0 xfailed. De två chatgpt-PDF:erna klarar `test_the_delivered_pdfs_carry_no_abandoned_claim` utan markering.
- [ ] **Step 10: Commit** (mallar, PDF:er, `scripts/tests/`). Meddelande: `build(chatgpt): omrendering, sidantal, förteckning, ankare och facit`.

### Task 10: Leveransvakten, förbudslistan fylls

**Files:**
- Modify: `scripts/tests/test_guide_delivery.py` (`GUIDE_DELIVERY["chatgpt"]["forbidden"]` och dess kommentar)

- [ ] **Step 1:** Mät kandidaterna i båda PDF:erna med Apple-planens snutt (Task 14 steg 1). Kandidaterna är de fem nya `borttaget`-raderna från Task 1 och de påståenden som rundans skrivande har strukit. Bara kandidater med 0 i båda tas in.
- [ ] **Step 2:** Lägg in dem. `CHATGPT-SKELETON` står kvar först. Skriv om kommentaren: vilka rader som speglar vaktblocket, vilka som är rundans strykningar och vilka ord som medvetet *inte* står där (`ChatGPT`, `GPT`, `Study`).
- [ ] **Step 3:** Bevisa vakten röd i en engångsworktree. Skriv tillbaka "Study and learn" i quick starten, rendera, kör `test_guide_delivery.py -k chatgpt` och förvänta FAIL. Riv worktreen.
- [ ] **Step 4:** Kör hela sviten. **Commit.** Meddelande: `test(chatgpt): förbudslistan bär rundans strykningar`.

### Task 11: Helgranskning och underlag för Johans redaktionella pass

- [ ] **Step 1:** Kör sviten i en orörd utcheckning: `git worktree add --detach .worktrees/chatgpt2-verify HEAD`, kör sviten där och riv worktreen med `git worktree remove --force .worktrees/chatgpt2-verify`. Förväntat: 0 failed, 0 xfailed, 0 xpassed. Notera talen och sha.
- [ ] **Step 2:** Svep filerna: `git diff --name-only main...HEAD | grep -v "^_unpublished/\|^docs/\|^scripts/\|^exports/" || echo "inget publicerat rört"`.
- [ ] **Step 3:** Läs båda PDF:erna som en lärare, sida för sida (`pdftoppm -png -r 110`). Lista i prioritetsordning:
  1. Meningar där rösten är osäker eller låter som säljspråk.
  2. Förbehåll som kan läsas fel, med datumlistan i Review Focus 5.
  3. Dubbleringar mellan sidor.
  4. Korsreferenser som pekar fel (`grep -nE "see (Part|page)|as described|below|above"`).
  5. Den tillfälliga chatten och raderingen (Review Focus 2).
- [ ] **Step 4:** Skriv rapporten till Johan på svenska i `docs/chatgpt-runda-2-granskning.md` (`git add -f`). Den innehåller:
  - svitens tal ur den orörda utcheckningen och sha;
  - sidantalet;
  - filsvepet;
  - inventeringens fördelning;
  - listan från steg 3;
  - de val han ska ta ställning till: citatet på sidan 25, ordpillerna och FAQ-frågorna.

  Commit.
- [ ] **Step 5:** Öppna båda PDF:erna och rapporten för Johan (`open`). **Pusha inte och öppna ingen PR** förrän Johan har gjort sitt redaktionella pass och sagt till (spec §6: hans pass är sista grinden).
