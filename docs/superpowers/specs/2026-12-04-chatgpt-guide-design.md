# ChatGPT for educators: ny guide och quick start till Skool

**Status:** godkänd av Johan 2026-12-04, med tillägget om nationella avtal (§1, §3, §5.1, §6).
Tillägg 2026-12-05 efter grinden (§9): Johans beslut och tre rättelser. §9 går före det den
rättar.
**Gäller:** den sjätte guiden i serien och den första som byggs från grunden sedan guiderna
lämnade sajten (omfångsbeslutet 2026-10-13). Systerguiderna är Claude, Copilot, Gemini, Apple
Intelligence och elevguiden. Apple-rundan (spec `2026-10-14-apple-intelligence-guide-update-design.md`)
är förebilden för arbetsgången.

**Rundan delas i två leveranser med var sin PR.** Skälet står i §4.

---

## 1. Vad som ska levereras, och varför

Kurs 08 i Skool, *The most common AI tools*, lovar "Gemini, Copilot, ChatGPT and Claude"
(`~/Projekt/Choosewise/skool/skool-setup.md` rad 129 och 150). Tre av fyra finns. ChatGPT saknas,
och det är verktyget flest lärare redan har öppet.

**Leveransen är två engelska PDF:er:**

| fil | vad |
|---|---|
| `_unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf` | guiden, ungefär 25 sidor |
| `_unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf` | quick starten, 2 sidor |

med redigerbara källor i `_unpublished/exports/` (`chatgpt-print-a4-en.html`,
`chatgpt-quick-start-en.html`) och byggskript i `exports/` (`build-chatgpt-pdf.py`,
`build-chatgpt-quickstart-pdf.py`), enligt husets regel att varje PDF har en HTML-källa.

**Läsaren (Johan 2026-12-04):** den enskilda educatorn, alltså en lärare eller en rektor. Inte
skolan eller huvudmannen som upphandlar. Del 3 talar därför till den enskilda läsaren om hens
konto och hens elever, inte om en utrullning.

**Kontot kan komma på tre vägar (Johans tillägg 2026-12-04):** läsarens eget konto, ett konto
via skolan eller huvudmannen, och ett konto via ett **nationellt avtal** mellan ett land och
OpenAI. Johans exempel är Estland. Guiden får alltså inte utgå från att läsaren har ett privat
konto. Den ska hjälpa läsaren att ta reda på vilket av de tre hen har, eftersom det avgör vilka
villkor som gäller för det hen skriver.

**Titeln (Johan 2026-12-04):** `ChatGPT for educators`, på omslaget, i den löpande sidfoten och i
quick starten. Samma form som Gemini-guiden, i linje med sajtens underrubrik
`AI & Digitalization for Educators`.

**Språket (Johan 2026-12-04):** bara amerikansk engelska (students, math, -ize), enligt
Choosewise-bytet 2026-11-24. Ingen svensk version.

---

## 2. Mål, icke-mål och anti-mål

**Mål.** Efter guiden ska läsaren:

1. veta vilket ChatGPT hen använder och vad det kontot gör med det hen skriver,
2. ha ändrat de inställningar som spelar roll innan hen skriver något om en elev,
3. kunna använda sex funktioner som förändrar lärarens vecka,
4. veta vad som gäller när elever själva använder ChatGPT (Johan 2026-12-04: ja, ta med det),
5. hitta Choosewise eget ChatGPT-material: Visual codes och Study codes (Johan 2026-12-04).

**Icke-mål**, alltså sådant rundan medvetet inte gör:

- ingen webbsida och ingen publicering på choosewise.education (Johan: "pdf:er i nuläget"),
- ingen svensk version,
- ingen lektionstext till Skool, och ingen ändring i `skool-setup.md` eller i community-sidans
  guidelista (`test_community_page.GUIDES`), som är publicerade eller ligger i ett annat repo,
- ingen jämförelse med Claude, Gemini eller Copilot i guidens prosa. Varje guide i kurs 08 står
  för sig.

**Anti-mål**, alltså det som gör guiden misslyckad även om den ser färdig ut:

- **Att lära ut custom GPTs.** Enligt OpenAIs hjälpsida stängs de av 2026-12-11 (se §3). En guide
  som visar hur man bygger en GPT är död dagen den läses.
- **Att påstå ett standardläge som inte är belagt.** Claude-guidens post P11 visade hur fyra
  källor kan peka åt tre håll om huruvida träning är på eller av. Guiden namnger inställningen,
  ger vägen och etiketten ordagrant och säger åt läsaren att kontrollera sitt eget konto. Den
  gissar inte.
- **Ett påstående som bara ett andrahandsled bär.** Varje faktapåstående har en primärkälla med
  datum i inventeringen, eller så står det inte i guiden.
- **Svensk inramning.** Noll `Swedish`, `Sweden` och `IMY` i guidens prosa. Systerguiderna
  internationaliserades just för att ta bort det. (Undantag: statistik som uttryckligen jämför
  länder, om en sådan används.)
- **Att guiden låter som en säljare eller som en junior.** Rösten är systerguidernas, lugn,
  vuxen och praktisk, och Johan skriver som den erfarna kollegan: 10 år som lärare, 7 som
  skolledare, 11 i EdTech.

---

## 3. Utgångsläget, mätt 2026-12-04

`main` = `599076dc`, en befintlig worktree (`blog-ai-detectors`), inga öppna PR:ar. Rundan
arbetar i `.worktrees/chatgpt-guide` på grenen `feat/chatgpt-guide-runda-1`.

**Systerguiderna:**

| guide | sidor | quick start | titelform |
|---|---|---|---|
| Copilot | 25 | 2 | `… for teachers and school leaders` |
| Apple Intelligence | 26 | 2 | `… for teachers and school leaders` |
| Gemini & Gemini Notebook | 44 | 2 | `… for educators` |
| AI for students | 22 | ingen (ägarbeslut) | frågan som titel, `for educators` |
| Claude (publicerad, äldre fotoomslag) | – | 2 | `The Educator's Guide to Claude` |

**Mallen är Apple Intelligence.** Print-ytan `_unpublished/exports/apple-intelligence-print-a4-en.html`
har del-öppnare med stora siffror, innehållsförteckning med `toc__title` / `toc__sub` /
`toc__page` och den delade A4-modellen. Quick starten `apple-intelligence-quick-start-en.html`
har sex funktioner på sidan 1 och fem uppgifter, en varningsruta, en pekare till guiden och en
licensrad på sidan 2. Copilot har exakt samma form.

**Vaktlagren som en guide registreras i**, mätt med `grep` efter `copilot` i `scripts/tests/`:
`surfacecheck.GUIDE_SURFACES`, `factinventory.INVENTORIES`,
`test_guide_surface_consistency.UNPUBLISHED_GUIDES`, `test_guide_toc.GUIDE_TOC`,
`test_guide_delivery.GUIDE_DELIVERY`, `pdf_body_text` (sidfötterna och quick start-kartan),
`pdf_fingerprint`, `test_guide_pdf_body_text`, `test_guide_pdf_font_weights`,
`test_build_scripts`, `test_guide_asset_paths`, `test_capture_guide_baseline` och `test_fonts`.
Planen mäter om listan; den här är en utgångspunkt, inte facit.

**Ytvakten antar fyra ytor och en webbyta.** `surfacecheck.check()` kräver att en `aktiv` rad
står på *både* webb- och printytan, och `test_unpublished_guides_surfaces_are_under_unpublished`
kräver `len(rels) == 4`. En guide som bara har en printyta blir röd i båda, av fel skäl. Se §4
för vad rundan gör med det.

**Två leads som ändrar innehållet.** De kommer ur websökningar 2026-12-04 och är **leads, inte
fakta** som specen godkänner. Båda verifieras mot primärkälla i runda 1:

1. **Custom GPTs stängs av.** OpenAIs hjälpsida *Custom GPT retirement and migration FAQ*
   (help.openai.com/articles/20001519) anger 2026-12-11 som planerat datum då GPTs slutar
   fungera. Att skapa nya GPTs har inte gått sedan omkring 2026-09-25 (planerat; Campus
   Technology anger ett annat datum för Enterprise). Ersättningen kallas plugins. Datumen var
   "planned" i källan, och det sista **infaller under rundan**.
2. **ChatGPT for Teachers är gratis till juni 2028, men bara för verifierade K–12-lärare i USA**
   (help.openai.com/en/articles/12844995, verifiering via SheerID). Den ursprungliga lanseringen
   i november 2025 sa juni 2027. För en läsare utanför USA finns alltså ingen gratis
   lärarversion. Det gör frågan om vilket konto läsaren använder viktigare än i Copilot-guiden.
3. **Nationella avtal finns.** OpenAI nämner samarbeten med utbildningsministerier, bland annat i
   Estland och Grekland. Enligt Johan har Estland ett sådant samarbete. Vad varje avtal ger
   lärare (till exempel ChatGPT Edu), för vilka och sedan när, är inte verifierat.

**Johans konto:** ChatGPT Plus (Johan 2026-12-04). Han svarar på frågor om vad han ser inloggad
(se §5.2). Observationer från inloggat läge är en egen källtyp, som i Claude-guiden.

---

## 4. Vägval

### 4.1 Guidens uppbyggnad: samma som Copilot och Apple (Johans val 2026-12-04)

| väg | vad | utfall |
|---|---|---|
| **A. Systerguidernas uppbyggnad** | Del 1 vilket ChatGPT och vilka inställningar först, Del 2 sex funktioner, Del 3 data och regler, FAQ | **vald.** Guiderna står sida vid sida i kurs 08, och läsaren känner igen upplägget |
| B. Uppbyggd kring lärarens uppgifter | planera, ta fram material, ge återkoppling, administrera | avvisad. Kurs 06 *What teachers do* är redan byggd så, och guiden skulle sticka ut bland systerguiderna |
| C. Alla funktioner i bredd | ett uppslagsverk | avvisad. Blir långt, åldras snabbast och tjänar inte den enskilda läraren |

### 4.2 Arbetsgången: två rundor, var sin PR (som Apple)

Johan vill ha samma grundlighet som Apple- och Gemini-rundorna (2026-12-04). Apple-specens skäl
gäller oförändrat: infrastrukturen går att verifiera med tester, innehållet är redaktionellt och
kräver Johans läsning. Delade får runda 1 mergas när den är grön, och runda 2 skriver på mark där
varje steg redan är bevakat.

**Avvisat:** *innehållet först, vakterna sist.* Det var det läget som lät Gemini-byggarens sidfot
bära ett pensionerat produktnamn på 43 av 44 sidor. *Allt i en gren:* Gemini-grenens 78 commits
blev en utredning i sig vid mergen.

**Skillnaden mot Apple:** det finns ingen guide att mäta. Runda 1 bygger därför ett
**skelett**, alltså omslag, innehållsförteckning, del-öppnare, rubriker, avslutning och
licens, utan brödtext. Skelettet renderas till riktiga PDF:er så att varje vakt har något
verkligt att läsa innan en mening skrivs.

### 4.3 En guide utan webbyta: vakten anpassas, ingen webbsida byggs (mitt beslut)

Webbytorna under `_unpublished/guides/` finns enligt kommentaren i
`test_guide_surface_consistency.py` "BARA för att vara andra halvan i den här vakten". Att bygga
en webbsida som ingen läser, bara för att mata en vakt, är fel riktning. Det strider också mot
Johans "pdf:er i nuläget".

**Beslut:** `chatgpt` kartläggs med **en** yta, `("en", "print")`. `surfacecheck.check()`
generaliseras så att den jämför mot **de ytor kartan anger för guiden**, inte mot det fasta paret
`("web", "print")`.

**Vakten får inte bli svagare för de fyrytsguider som redan finns.** Dagens längdkrav `== 4` blir
rött om någon av en guides fyra ytor tappas ur kartan. Ett krav som bara härleds ur kartan kan
inte se att kartan själv tappar en rad. Därför ersätts `== 4` av två regler som tillsammans
fångar varje enskild yta som tappas:

1. **Varje språk en guide har i kartan har en printyta.** PDF:en renderas ur printytan, så en
   guide utan printyta för ett språk är alltid fel. Regeln fångar en tappad printyta.
2. **Diskskanningen** i `test_every_unpublished_guide_web_surface_is_accounted_for`, som i dag
   bara läser `_unpublished/guides/*/index.html`, utökas till de svenska webbytorna
   `_unpublished/sv/guider/*/index.html`. Den fångar då en tappad webbyta på båda språken.
   (Printytorna kan inte skannas på samma sätt: `_unpublished/exports/*-print-a4-*.html` rymmer
   också filer som inte är guider, till exempel `ai-or-human` och `ai-os-guide`.)

**Följdändring:** `test_the_real_forbidden_list_would_catch_a_reintroduction` skriver i dag in
sin provsträng i `("en", "web")` och skulle krascha för `chatgpt`. Den generaliseras så att den
skriver in i en yta som guiden faktiskt har.

**Beviset:** i en engångsworktree stryks, för Copilot, en yta i taget ur kartan (engelsk webb,
engelsk print, svensk webb, svensk print), och varje strykning ska ge rött. Därefter körs samma
prov för `chatgpt`s enda yta.

**Avvisat:** en undantagslista för print-only-guider, och en uttrycklig lista med förväntade
ytor per guide. Båda vore ytterligare en lista att hålla i synk med kartan.

---

## 5. Runda 1: mät, inventera, bygg skelettet och vakta

### 5.1 Påståendeinventeringen är rundans egentliga leverans

`docs/guide-facts-chatgpt.md`, registrerad i `factinventory.INVENTORIES` under nyckeln
`chatgpt`. Den skrivs **innan** guiden. Varje påstående guiden kommer att göra får id (med ett
prefix som ingen annan inventering använder), värde, **primärkälla med datum** och verdikt.
Källor läses **ordagrant**: sidan hämtas som rå HTML och texten extraheras lokalt. Ingen sida
sammanfattas av ett annat språkmodellanrop, enligt husets regel sedan Claude-guidens P04.

**Ämnen som inventeringen ska täcka** (kandidater, inte facit):

- **Planerna**: Free, Go, Plus, Pro, Business, Enterprise, Edu, ChatGPT for Teachers. Pris i
  USD, vad varje plan ger och tillgänglighet utanför USA.
- **ChatGPT for Teachers**: vem som kvalificerar sig, till när den är gratis och vilka
  dataskydd OpenAI lovar. Ordagrant, särskilt om FERPA.
- **Nationella avtal**: vilka länder som har ett avtal med OpenAI som ger lärare (och elever)
  tillgång, med Estland som Johans utgångspunkt och Grekland som lead. För varje land: vem som
  omfattas, vilken plan det ger, sedan när, och vilka datavillkor avtalet säger. Primärkälla är
  OpenAI och landets eget ministerium eller program. Ett land som bara nämns i ett
  pressmeddelande, utan att det framgår vad lärare faktiskt får, tas inte med i guiden.
- **Data**: träning på samtal per plan, med inställningens väg och etikett ordagrant; tillfällig
  chatt och hur länge den sparas; minnet; export; radering och dess undantag; vad OpenAI säger om
  att sälja data.
- **Åldersgränser och elever**: minimiålder, föräldrars samtycke, föräldrakontroller,
  åldersbedömning, och om elever får använda Edu och ChatGPT for Teachers.
- **Funktionerna**: kandidaterna till Del 2 är Projects, Canvas, bildgenerering, Study mode
  ("Study and learn"), Deep research och röst. Reserver: minnet, ChatGPT agent, Record,
  connectors/appar och plugins. För varje: vilka planer som har den, och vad den heter i
  gränssnittet i dag.
- **Custom GPTs**: hur det blev efter 2026-12-11. Läs om källan **den dagen eller senare**, inte
  före.
- **Modellnamnen** i modellväljaren på ett Plus-konto.
- **EU**: AI Act artikel 4 (gäller sedan 2025-02-02), riskbenämningarna `Unacceptable risk` /
  `Transparency risk` / `Minimal or no risk`, och bilaga III-högrisk för utbildning
  (2027-12-02 enligt Gemini-rundan). Värdena **ärvs** från Claude-inventeringens P13 och
  Gemini-inventeringen som korsreferens, och kontrolleras en gång mot primärkälla för att se om
  något ändrats sedan oktober. De hämtas inte om från grunden.
- **Choosewise egna sidor**: att `choosewise.education/visual-codes/` och
  `choosewise.education/visual-codes/study/` svarar, och vad de innehåller. Mätt 2026-12-04 i
  repot: Study codes är "Visual codes for studying", alltså bildkoder för "any chatbot that
  generates images, such as ChatGPT or Gemini". De hör ihop med bildgenereringen, inte med
  Study mode (se §6).

### 5.2 Frågor till Johans inloggade Plus-konto

Inventeringen samlar alla frågor som bara en inloggad skärm kan besvara i **en** lista
(Q1, Q2 …). Varje fråga ska ha den exakta vägen att klicka och vad som ska läsas av. Johan svarar
i grinden (§5.5). Det han ser noteras som förstahandsobservation, en egen källtyp, med samma
gräns som i Claude-guiden: ett konto, en plan och okänd historik för inställningarna.

### 5.3 Skelettet

- `_unpublished/exports/chatgpt-print-a4-en.html`, kopierad ur Apples printyta: omslaget med
  titeln, underrubrik som platshållare, tre ordpiller (ord väljs i runda 2), byline och
  datumstämpel; innehållsförteckningen; del-öppnarna 01–03; FAQ-rubriken; avslutningen med bio,
  signatur och fullständig licens.
- `_unpublished/exports/chatgpt-quick-start-en.html`, kopierad ur Apples quick start: rubrikraden
  `CHATGPT QUICK START · FOR EDUCATORS`, sex tomma funktionsrutor, fem tomma uppgifter,
  varningsrutan, pekaren och licensraden.
- `exports/build-chatgpt-pdf.py` och `exports/build-chatgpt-quickstart-pdf.py`: **bara
  engelska** i `jobs`. Därmed finns ingen svensk fil att skydda med `untouched`.
- Del-öppnarna har bildplatser (`part-opener-image`) i samma storlek som i Apple, med en neutral
  platshållarbild. Sidkartan räknar alltså med fotona från början.
- Sidfotens text i byggaren och i `pdf_body_text.PLAYWRIGHT_FOOTERS` lyder `ChatGPT for educators`.
- Ingen Crestiora-typografi (Playfair Display, Inter) någonstans. Blueprint-tokens ärvs.

Skelettets platshållare bär en markör som bara den här guiden använder (till exempel
`CHATGPT-SKELETON`), så att ett skelett aldrig kan levereras som en guide (se §5.4).

### 5.4 Vakterna

`chatgpt` registreras i varje lager i §3 som gäller en print-only-guide med quick start.
Ändringen enligt §4.3 görs först. Varje ny vaktrad **bevisas röd** genom att den bryts med flit
i en engångsworktree och sedan blir grön när den lagas.

**Hur skelettet möter vakter som förutsätter en färdig guide.** Allt nedan är husets befintliga
mekanismer, och ingen delad vakt skrivs om för att ge plats åt skelettet:

- **Förbudslistan i leveransvakten** (`GUIDE_DELIVERY["chatgpt"]["forbidden"]`) får två slags
  strängar. (a) Skelettmarkören, som **står** i skelettets PDF:er. Därför står båda PDF:erna i
  `XFAIL_UNTIL_RERENDERED`, som är strikt, tills runda 2 renderar rent, precis som elevguiden
  gjorde. Markören uppfyller också `test_each_guides_forbidden_list_is_its_own`, eftersom ingen
  annan guide bär den. (b) Inaktuella påståenden som inventeringen visat vara fel, till exempel
  slutdatumet juni 2027 för ChatGPT for Teachers. De är mätta på noll träffar innan de skrivs in.
- **Inventeringens vaktblock** får `aktiv`-rader för det skelettet redan bär (titeln, licensen)
  och `borttaget`-rader för samma inaktuella påståenden. Att `borttaget` förbjuder ett påstående
  som aldrig har skrivits stämmer med betydelsen sedan 2026-10-09: `borttaget` betyder "får inte
  finnas", inte "har strukits". Det uppfyller `test_every_guides_guard_block_is_not_empty` och
  provet för återinförande utan att någon rad hittas på.
- **Quick startens sidantal.** Skelettets quick start påstår inget sidantal. Den står därför i
  `NO_PAGE_CLAIM` med en platshållare som är unik för guiden (inte Apples `[PAGE_COUNT]`, som
  redan är förbjuden där). Runda 2 skriver påståendet och stryker posten.
- **Innehållsförteckningen.** Skelettets sidnummer sätts så att de stämmer mot skelettets egen
  rendering. TOC-vakten är alltså grön redan i runda 1, utan xfail, eftersom
  `XFAIL_UNTIL_RECOUNTED` är strikt och skulle bli röd om numren råkade stämma. Ankarna är
  skelettets egna strängar utan produktnamn och väljs om i runda 2.

### 5.5 Grinden: Johan läser innan en mening skrivs

Runda 1 slutar med en rapport till Johan som innehåller:

1. inventeringen, med varje verdikt,
2. Q-listan att besvara inloggad,
3. **sidkartan**: guidens ungefär 25 sidor, en rad per sida med vad sidan bär och vilken
   inventeringspost den vilar på. Varje sida har en ägare (lärdomen från Apple-rundans fyra
   sidor utan ägare),
4. de innehållsbeslut som inventeringen tvingar fram, till exempel vilka sex funktioner som
   blir kvar om en kandidat är plan-spärrad eller bytt namn.

Runda 2:s plan skrivs först när Johan har svarat.

### 5.6 Vad som gör runda 1 klar

- Sviten är grön i en **orörd utcheckning** av grenens HEAD, inte i arbetsträdet.
- Varje ny vaktrad har setts röd och sedan grön.
- `chatgpt` finns i varje lager, och ytvakten är generaliserad enligt §4.3 med oförändrat
  beteende för fyrytsguiderna.
- `docs/guide-facts-chatgpt.md` finns, med primärkälla och verdikt för varje post.
- Skelettets två PDF:er är renderade.
- En filsvep över grenen visar att bara `_unpublished/`, `docs/`, `scripts/` och `exports/` är
  ändrade, och att ingen publicerad fil är rörd.
- Grindrapporten (§5.5) är lämnad.

---

## 6. Runda 2: skriv, rendera och granska

Designen nedan är bindande. Ordningen inuti är planens sak.

**Del 1, Get started.** Vilket ChatGPT läsaren använder, längs de tre vägarna i §1:

- ett eget konto (Free, Go, Plus, Pro),
- ett konto via skolan eller huvudmannen (Edu, Business), där ChatGPT for Teachers är fallet för
  K–12-lärare i USA,
- ett konto via ett nationellt avtal, med de länder inventeringen belägger, daterade "as of".

För varje väg står vad kontot gör med det läsaren skriver och hur läsaren ser vilken väg hen är
på. Därefter kommer de inställningar som ska ändras först, med exakta vägar och etiketter ur
inventeringen. Landsexemplen skrivs så att guiden inte blir fel när ett nytt land tillkommer.
Den som inte hittar sitt land får frågan att ställa till sin skola, inte ett "finns inte".

**Del 2, Work smarter.** Sex funktioner som förändrar lärarens vecka, med samma form som Copilot
och Apple: vad funktionen gör, ett klassrumsexempel och en rad om var datan tar vägen. Vilka sex
avgörs i grinden. Hänvisningen till Choosewise står där läsaren möter funktionen: en ruta vid
bildgenereringen med **både** Visual codes och Study codes, eftersom båda är bildkoder (§5.1).
Rutan trycker de öppna verktygens adresser, `choosewise.education/visual-codes/` och
`choosewise.education/visual-codes/study/`. Det är sidor utan e-postgrind som finns och svarar,
med samma prejudikat som Gemini-guidens tryckta adress till `/infographic-styles/`. De
e-postgrindade PDF-sidorna under `/free/` används inte, eftersom läsaren redan är med i
communityt. Custom GPTs nämns högst som historik, med vad som ersatt dem. De lärs inte ut.

**Del 3, Data and the rules.** Riktad till den enskilda läsaren:

- träning och inställningarna, på det sätt anti-målet i §2 kräver,
- elevdata: avidentifiera innan något skrivs in,
- elevernas egen användning (en sida): åldersgräns, föräldrakontroller och vad en lärare bör
  veta, med hänvisning till kurserna 09–10 *AI lessons for students* i communityt, vid namn och
  utan URL,
- ett kort avsnitt om AI Act med de ärvda värdena,
- rutan "three things to check where you work", som i systerguiderna.

**FAQ.** Frågor som lärare faktiskt ställer, skrivna mot inventeringen.

**Quick start.** Sidan 1 har samma sex funktioner som Del 2, i en mening var. Sidan 2 har fem
uppgifter att prova i dag, varningsrutan (vilket konto, avidentifiera elevdata, kontrollera de
lokala reglerna), en rad om Visual codes och Study codes med samma två adresser, pekaren "the N-page guide ships
alongside this quick start in the community" **utan URL** (beslutet 2026-10-13) och
licensraden. Sidantalet N vaktas mot den renderade guiden av
`test_every_quick_starts_page_count_claim_matches_its_rendered_main_guide`.

**Fotona (Johan 2026-12-04: tre nya foton i samma stil).** Copilot-, Apple- och elevguiden har
ett foto överst på varje del-öppnare, i varm skrivbordsstil. ChatGPT-guiden får tre nya i samma
stil, så att guiderna hör ihop i kurs 08, men inga återanvända.

- **Stil:** systerguidernas foton (`_unpublished/guides/{copilot,apple-intelligence}/assets/part-*-opener.webp`)
  används som stilreferens. Inga skärmar med ChatGPT:s eller OpenAIs gränssnitt, inga logotyper
  och ingen läsbar text. Skärmarna är mörka, som i systerguiderna. Bilderna ska hålla Johans
  krav på redaktionell premiumkvalitet utan AI-slarv.
- **Leverantör:** enligt Johans ordning, alltså OpenArt först om månadens krediter räcker, annars
  den billigaste av Tein, kie och fal med exakt rätt modell.
- **Grind:** Johan godkänner fotona innan de läggs in i guiden.
- **Plats:** guiden har ingen webbyta, så fotona ligger i `_unpublished/assets/images/guides/chatgpt/`
  och refereras som `../assets/images/guides/chatgpt/part-N-opener.webp` från
  `_unpublished/exports/`. Sökvägen börjar med `..` och läses därför av
  `test_guide_asset_paths.py`, där båda ChatGPT-byggarna läggs till i `SCRIPTS`. Fotona sparas
  som optimerade webp i ungefär samma storlek som systerguidernas.

**Omslag och bio.** De tre ordpillerna väljs ur de sex funktionerna. Bion är systerguidernas:
28 år, varav 10 som lärare på högstadiet, 7 som skolledare och 11 i EdTech, i dag egen konsult.
Datumstämpeln anger månaden för den slutliga renderingen.

**Stoppvillkor för omfånget.** Guiden får växa, men varje tillägg mäter sidan **innan** det
skrivs (lärdomen från Gemini: 9,5 mm luft på sidan 28).

**Omrenderingen stänger rundan.** Den sätter sidantal, innehållsförteckningens nummer och nya
ankare (utan produktnamn, pris eller datum, valda ur `pdftotext`-utskriften) och quick
startens sidantalspåstående (posten i `NO_PAGE_CLAIM` stryks). Förbudslistan fylls på med de
påståenden runda 2:s skrivande har strukit, var och en mätt på noll träffar i den nya PDF:en.
Skelettmarkören står kvar på listan. `XFAIL_UNTIL_RECOUNTED` och `XFAIL_UNTIL_RERENDERED`
**töms**.

**Helgranskning, och sedan Johans redaktionella pass som sista grind**, som Gemini Task 18–20
och Apple.

---

## 7. Fällor

1. **Det sista GPT-datumet infaller mitt i rundan.** Inventeringens post om custom GPTs läses om
   2026-12-11 eller senare, och guiden beskriver utfallet, inte planen.
2. **ChatGPT ändras varje månad.** Varje post får datum. Om runda 2 börjar mer än två veckor efter
   att runda 1 är klar läses posterna om planer, priser och funktioner om innan de skrivs in.
3. **Pröva aldrig en vakt genom att sabotera arbetsträdet du mäter i.** Använd en engångsworktree
   (Apple §6.1).
4. **Sidfoten sitter i Python.** `PLAYWRIGHT_FOOTERS` är handkopierad ur byggarna. Läs sidfotens
   strängar manuellt vid varje omrendering (Apple §6.2).
5. **Grönt av fel skäl.** En vakt som inte har setts röd är ett påstående (Apple §6.5). Det gäller
   särskilt generaliseringen i §4.3: den ska fälla en fyrytsguide som tappar en yta lika säkert
   som förut.
6. **`/usr/bin/python3`** är den enda interpretern med pytest, Playwright och Pillow.
7. **`test_prompt_pdf_parity.py`** har ett maskinlokalt facit i `/tmp` och kan vara rött av skäl
   som inte har med rundan att göra. Kör `git fetch` och mät mot `main` innan något kallas
   preexisterande.

---

## 8. Utanför omfånget

- Publicering av någon ChatGPT-yta på choosewise.education.
- En svensk version.
- Lektionstext i Skool, raden i `skool-setup.md` och community-sidans guidelista. Det tar Johan
  ställning till när PDF:erna är klara.
- Ändringar i systerguiderna, utom den guide-breda generaliseringen av ytvakten i §4.3.

---

## 9. Tillägg 2026-12-05: grindens beslut och tre rättelser

Johan läste grindrapporten (`docs/chatgpt-runda-1-grind.md`) och valde **förslaget i beslut 1–7
och 9**. Beslut 8 fattades för sig: **ingen bio**. Besluten nedan binder runda 2 och går före det i
§3, §5.1 och §6 som de rättar. Varje sakuppgift har sin post i `docs/guide-facts-chatgpt.md`.

### 9.1 Rättelser (beslut 9)

1. **Study mode heter "Study"** och nås med @study (O51, O52, Johans skärm 2026-12-05), inte
   "Study and learn" som i §5.1.
2. **Reserverna i §5.1:** "ChatGPT agent" heter i dag ChatGPT Work (O57), och "connectors/appar"
   är appar under Plugins (O59, O60).
3. **Datumet i §3:** att nya GPTs inte kunnat skapas sedan omkring 2026-09-25 stämmer inte. Det
   var ett planerat datum för Enterprise och ersattes av 2026-10-26 (O65). För privata konton
   finns inget belagt datum (O63), så guiden anger inget.

### 9.2 Besluten som binder runda 2

1. **Del 2 har de här sex funktionerna:** Projects, bildgenerering (ChatGPT Images, med
   Choosewise-rutan för Visual codes och Study codes), Study mode, Deep research, röst (ChatGPT
   Voice) och minnet. Deep research får förbehållet att den inte finns i alla länder (O53).
   Röstavsnittet skrivs om läget Live efter omläsningen den 11 december eller senare (O54).
   Canvas tas inte med (O49). Omslagets tre ordpiller väljs ur de sex.
2. **Nationella avtal i Del 1:** Estland, daterat och med att avtalet med OpenAI löper ut i
   februari 2027 (O15), och Kazakstan (O17). Grekland nämns bara som exempel på en pilot (O16),
   och Slovakien bara som exempel på ett statligt erbjudande med flera leverantörer, inte som ett
   ChatGPT-avtal (O18). Indien, Jordanien, Italien, Trinidad och Tobago, Förenade Arabemiraten och
   Singapore nämns inte (O19–O24).
3. **ChatGPT for Teachers:** "free through June 2028", daterat, med OpenAIs hjälpartikel som
   källa och aldrig juni 2027 (O10, O11). Det står att planen bara gäller i USA.
4. **Träningens standardläge:** guiden skriver att delning för träning är påslagen som standard
   på Free, Plus och Pro *enligt OpenAI*, med källan, och säger åt läsaren att kontrollera sitt
   eget reglage (O30).
5. **Priser:** planerna nämns utan belopp, med en hänvisning till prissidan (O02, O04).
6. **Modellnamn:** guiden namnger inga modeller eller versionsnummer. Den talar om
   resonemangsnivån och dess tre lägen, "Instant", "Medium" och "High", och låter läsaren se efter
   på sitt eget konto (O68, O69).
7. **"Study codes"** skrivs med gement c i både guiden och quick starten (O73).
8. **Ingen bio.** Avslutningen har signaturen och licensen, som Copilot-, Apple- och
   Gemini-guiden. Raden om bion under "Omslag och bio" i §6 gäller inte.

### 9.3 Skärmens etiketter

Johan läste av sitt Plus-konto 2026-12-05, på svenska (Q1–Q13) och på engelska (Q14, Q15).
Guiden skriver knapparnas och menyernas namn så som Q14 läste av dem. Där dokumentationen säger
något annat gäller skärmen. Två avläsningar binder texten:

- **En tillfällig chatt kan använda minnet** ("This chat can reference memory, plugins, and custom
  instructions, but it won’t appear in your history"), och det finns ingen kontroll för det i
  chatten. Guiden skriver aldrig att en tillfällig chatt inte använder minnet. Den som inte vill
  att den gör det hänvisas till "Enable memory" under Settings → Personalization (O34–O36).
- **Vägarna** guiden ger är de som är avlästa:
  - "Improve the model for everyone" och "Export data" under Settings → Data controls;
  - "Delete account" och "Age" under Settings → Account;
  - "Parental controls" under Settings;
  - + → "Create image", "Deep research" och "Work in a project";
  - @study.

  Images och Projects nås också via de tre prickarna i ikonraden (O27–O29, O37, O39, O45, O46,
  O48, O50, O51, O53).
