# Grindrapport: ChatGPT-guiden efter runda 1

**2026-12-04, till Johan.** Runda 1 är klar så när som på slutgranskningen. Innan runda 2 skriver
en enda mening i guiden behöver jag fem saker från dig:

1. **Svar på Q1–Q13**, inloggad på ditt Plus-konto på chatgpt.com (avsnitt 3). Läs bara av, och
   klicka inte på något som ändrar en inställning.
2. **Vilka sex funktioner** som blir Del 2. Förslaget står i avsnitt 5, och det öppna valet gäller
   plats 6.
3. **Vilka länders nationella avtal** guiden nämner (avsnitt 5).
4. **Om guiden ska ha en bio**, och i så fall med vilka ord (beslut 8 i avsnitt 5).
5. **Ja eller nej till beslut 3–7 och 9** i avsnitt 5: slutdatumet för ChatGPT for Teachers, hur
   träningens standardläge beskrivs, priserna, modellnamnen, namnet på studiesidan och ett
   tillägg till specen.

Planen för runda 2 skrivs när du har svarat.

**Uppdatering 2026-12-05:** punkt 1 är besvarad. Du läste av Q1–Q13, men gränssnittet var på
svenska. Svaren visar därför var sakerna sitter, men inte vad de heter på engelska. Vad de
avgjorde står i inventeringen under `## Johans avläsning 2026-12-05`. Samma dag läste du av
**Q14**, samma skärmar på engelska, och svarade på **Q15** i chatten. Nu finns alla etiketter
som guiden behöver på engelska, och ingen post väntar längre på en avläsning.

**Punkt 4 är beslutad 2026-12-05:** guiden har ingen bio. Choosewise-varumärket gäller, som i
de tre produktguiderna (beslut 8). **Punkterna 2, 3 och 5 är beslutade samma dag:** alla förslag
i avsnitt 5 gäller. Grinden är stängd, och tillägget står i specens §9.

## 1. Vad runda 1 gjorde

Runda 1 inventerade allt guiden kommer att påstå om konton, data, elever och funktioner: 74
poster, var och en med primärkälla, datum, ordagrant citat och verdikt, och 13 frågor som bara
din inloggade skärm kan besvara. Den byggde guidens och quick startens skelett (omslag,
innehållsförteckning, del-öppnare, FAQ-rubrik och avslutning, men ingen brödtext) och renderade
det till två PDF:er, `_unpublished/assets/pdfs/guides/chatgpt-guide-en.pdf` och
`_unpublished/assets/pdfs/guides/chatgpt-quick-start-en.pdf`, som hålls tillbaka från leverans
tills runda 2 har skrivit texten. Den kopplade in guiden i alla kontroller som systerguiderna
har, så att testsviten redan nu stoppar de åtta inaktuella formuleringar som räknas upp under
*Inaktuellt* i avsnitt 2.

**Kontrollen:** hela testsviten är grön i en orörd utcheckning av grenen (3268 godkända, 0 fel;
de två skelett-PDF:erna är medvetet markerade som väntande tills runda 2). Bara mapparna
`_unpublished/`, `docs/`, `scripts/` och `exports/` är ändrade, och ingen publicerad fil är rörd.

## 2. Inventeringen

Inventeringen ligger i `docs/guide-facts-chatgpt.md`. Varje påstående i guiden ska ha en post
där, och det som inte är `belagt` skrivs inte in utan ditt beslut. Räkningen gäller postens
huvudverdikt:

| verdikt | antal | vad det betyder |
|---|---|---|
| `belagt` | 56 | en primärkälla säger det ordagrant, och ingen läst källa säger emot |
| `motstridigt` | 4 | OpenAIs egna sidor säger olika saker; båda står i posten |
| `obelagt` | 6 | ingen läst primärkälla bär påståendet |
| `inaktuellt` | 7 | var OpenAIs egen uppgift men är ersatt; guiden får inte skriva det |
| `väntar på Q2` | 1 | bara din skärm kan avgöra |
| **summa** | **74** | |

### Motstridigt

- **O10, ChatGPT for Teachers gratis till juni 2028.** Fyra OpenAI-sidor säger juni 2028,
  prissidans FAQ säger fortfarande juni 2027. Arkivet visar att 2027 var den ursprungliga
  uppgiften. Guiden skriver juni 2028 med datum och källa (beslut 3).
- **O35, om en tillfällig chatt kan läsa dina sparade minnen.** Hjälpartiklarna från december
  säger ja om man väljer "Personalized", en policysida från mars säger nej. Guiden får inte
  skriva att en tillfällig chatt aldrig använder minnen. Q5 visar vad skärmen erbjuder.
- **O49, canvas.** Enligt OpenAIs logg togs canvas bort ur GPT-5.5-modellerna i maj 2026 och
  finns bara kvar en tid i äldre modeller. Hjälpartikeln är borta, men tre andra artiklar nämner
  canvas fortfarande. Canvas blir inte en av de sex funktionerna.
- **O69, vilken modell Free ger.** Prissidan och hjälpartikeln säger olika. Hjälpartikeln
  beskriver ett modellbyte som rullas ut just nu, vilket kan förklara skillnaden. Guiden namnger
  inte Free-planens modell (beslut 6).

### Obelagt

Fem av de sex ingår i OpenAIs program för utbildningsministerier, och för dem säger ingen läst
primärkälla vad lärarna faktiskt får. Indien kommer ur ett annat program, OpenAIs Learning
Accelerator: där lovar OpenAI lärarna tillgång till ChatGPT, men ingen läst källa säger vad som
hände sedan. Inget av de sex nämns i guiden.

- **O19, Indien:** bara OpenAIs eget löfte från augusti 2025, utan plan eller startdatum, och
  ingen ministeriekälla är läst.
- **O20, Jordanien:** OpenAI beskriver en AI-assistent, Siraj, inte ChatGPT-konton för lärare.
- **O21, Italien:** partnern är universitetens rektorskonferens, och inget sägs om skolan.
- **O22, Trinidad och Tobago:** står i programmet, men ingen läst källa säger vad lärarna får.
- **O23, Förenade Arabemiraten:** samma sak.
- **O24, Singapore:** OpenAI stöder ministeriets egna verktyg och håller workshoppar för lärare,
  men konton nämns inte.

### Inaktuellt

Guiden får inte skriva något av detta. Testsviten stoppar exakt åtta strängar: *June 2027*,
*Study and learn*, *select agent mode*, *App Directory*, *September 25, 2026*,
*February 11, 2027*, *build your own GPT* och *publish it to the GPT Store*. Andra
formuleringar av samma sak släpper den igenom, så dem får skrivandet själv undvika.

- **O11:** att ChatGPT for Teachers är gratis till juni 2027. Ersatt av juni 2028.
- **O52:** att Study mode slås på via "Study and learn". I dag heter valet "Study", eller så
  skriver man @study.
- **O57:** att man väljer "agent mode". Ersatt av ChatGPT Work. Bara instruktionen stoppas; en
  historisk mening som "Work ersätter agent mode" är tillåten.
- **O60:** "connectors" och "App Directory". I dag ligger kopplingarna under Plugins. Bara
  *App Directory* stoppas, inte ordet connectors.
- **O65:** 2026-09-25 och 2027-02-11 som datum för custom GPTs. Båda är ersatta. 2026-10-26 gäller
  däremot fortfarande, som det datum då berörda Enterprise-arbetsytor slutade kunna skapa nya GPTs.
- **O66:** att vem som helst kan bygga en egen GPT. Det går inte längre på privata konton.
- **O67:** att läraren publicerar sina GPTs i GPT Store. Det går inte heller på privata konton.
  Bara instruktionen stoppas, inte namnet GPT Store.

### Fem belagda poster med en osäker del

Fem poster är belagda i huvudsak men har en del som är motstridig eller obelagd:

- **O15, Estland:** OpenAI säger att lärarna har ChatGPT Edu. Programmet självt skrev först "the
  paid version of ChatGPT or Gemini" och skriver i sin nyaste text (2026-11-19) "a paid version
  of ChatGPT". Guiden nämner ingen plan.
- **O16, Grekland:** källorna anger olika startår (2024 eller läsåret 2025/26). Guiden anger
  inget startår.
- **O18, Slovakien:** vilken ChatGPT-plan lärarna får, och på vilka datavillkor, står ingenstans.
- **O53, Deep research:** vilka länder som har funktionen och hur många körningar varje plan ger
  står ingenstans. Guiden säger att den inte finns överallt och lovar den inte.
- **O63, custom GPTs:** sedan när privata konton inte kan skapa nya GPTs står ingenstans. Guiden
  anger inget datum.

**Det som väntar på din skärm:** O28 (var planens namn syns) väntar helt på Q2, och femton andra
poster väntar delvis på din skärm, för exakta etiketter och vägar.

**En begränsning i underlaget.** Go-planens dollarpris, 8 dollar i månaden i USA, kommer bara ur
OpenAIs lanseringsinlägg från 2026-01-16. Prissidan visar kronor härifrån, och ett försök att
läsa OpenAIs prisdata för USA direkt nekades av behörighetssystemet. Det kringgicks inte, och
ingen post bygger på den datan. Det är ett skäl till beslut 5.

## 3. Frågorna till ditt Plus-konto

Frågorna står här ordagrant som i inventeringen, och därför talar texten om dig i tredje person.

Varje fråga gäller Johans **Plus-konto på webben** (chatgpt.com, inloggad). Svaren noteras som
förstahandsobservationer med datum, och med gränsen i ingressen: ett konto, en plan, okänd
historik för inställningarna. Läs av texten **ordagrant**, med versaler och skiljetecken, och ta
gärna en skärmbild. Klicka aldrig på en knapp som ändrar något.

| fråga | gäller | klickväg | vad som ska läsas av |
|---|---|---|---|
| Q1 | O29, O32 (O30) | Profilmenyn (namnet eller profilbilden längst ned till vänster) → Settings → Data controls | (a) Den exakta texten på träningsreglaget, och eventuell förklarande text under det. Står det "Improve the model for everyone"? (b) Reglagets läge. Det noteras, men belägger inte standardläget (se O30). (c) Röstens träningsreglage: står raden "Include your audio recordings" (och "Include your video recordings") här, som röstartikeln anger (O32, O54)? Exakt text. Om inte: finns en separat rad för röstläget (voice) någon annanstans i Settings? Exakt text och väg. |
| Q2 | O28 | Profilmenyn → Settings, och profilmenyn själv | (a) Står planens namn ("Plus") i profilmenyn? Exakt text. (b) Vilka av flikarna "Account", "My Plan" och "Billing" finns i Settings? (c) På vilken flik står planens namn, och med vilken text? |
| Q3 | O27 | Profilmenyn | Exakt vad menyn visar överst: e-postadress, en rad "Personal", en lista över arbetsytor eller något annat. Har kontot inga skol- eller företagsarbetsytor visar svaret hur den första vägen (eget konto) ser ut; har det sådana, notera även deras namn och hur de skiljs från det privata. |
| Q4 | O36 | Profilmenyn → Settings → Personalization → Memory | Exakt vilka kontroller som visas, med namn (Memory, Reference saved memories, Reference chat history, Memory summary, Manage, Saved memories eller annat), och i vilken ordning. |
| Q5 | O34, O35 | Ny chatt (knappen för ny chatt överst i sidomenyn) | (a) Den exakta texten på knappen för tillfällig chatt ("Temporary" eller "Temporary chat") och var den sitter. (b) När den är vald: erbjuds valet "Personalized" eller "Unpersonalized" innan första meddelandet? Exakt text. (c) Den förklarande text som visas, ordagrant, särskilt om den nämner 30 dagar eller minnen. Skicka inget meddelande. |
| Q6 | O37, O39 | (a) Profilmenyn → Settings → Data controls; (b) Profilmenyn → Settings → Account | (a) Exakt text på raden och knappen för export ("Export data", "Export"). Klicka inte vidare. (b) Exakt text på raden och knappen för att radera kontot ("Delete account", "Delete"). **Klicka inte på knappen.** |
| Q7 | O45 | Profilmenyn → Settings, alla flikar | Finns en post för föräldrakontroller ("Parental controls" eller liknande) på ett vuxet Plus-konto? Exakt namn och väg. Koppla inte ihop något konto. |
| Q8 | O46 | Profilmenyn → Settings → Account | Finns raden "Age"? Exakt text på raden och vilken ålderskategori den visar. |
| Q9 | O48, O50, O53, O61, O63, O74 | Sidomenyn till vänster, utfälld (och "Explore", om den finns) | Varje post i sidomenyn ordagrant och i ordning, till exempel "Projects", "Images", "Plugins", "GPTs" eller "Explore GPTs", "Deep research", "Codex", "Space" eller "Library". Ligger "Images" i sidomenyn eller under "Explore"? Klicka inte på något som skapar något. |
| Q10 | O49, O50, O51, O52, O53, O59 | En ny chatt i Chat (inte Work): knappen + i meddelanderutan, och "More" om den finns. Skriv sedan @study i rutan | (a) Varje post i +-menyn ordagrant, även under "More". Står det "Study", "Study and learn" eller något annat? Finns "Canvas"? Står det "Deep research"? Vad heter posten för bilder? (b) Vilket förslag visas när du skriver @study? **Skicka inget**, och radera texten efteråt. |
| Q11 | O68 (O69) | En ny chatt i Chat: kontrollen för modell och tankenivå i meddelanderutan (etiketten ovanför reglaget, till exempel "High ›") | (a) Vad står överst: "Latest", "GPT-6.2", "GPT-6" eller något annat? (b) Vilka modeller och tankenivåer listas, ordagrant och i ordning ("Instant", "Medium", "High", "Extra High", "GPT-5.6 Sol" …)? Byt inte modell. |
| Q12 | O62, O63, O66, O67 | Sidomenyn → "GPTs" eller "Explore GPTs" (eller `chatgpt.com/gpts`) | (a) Finns knappen "Create"? **Klicka inte.** (b) Visas ett meddelande om att GPTs pensioneras? Exakt text och datum. (c) Står "GPT Store" någonstans på sidan? (d) Om kontot har egna GPTs under "My GPTs": står "Migrate to plugin" där? **Klicka inte.** Läs gärna av (b) igen efter 2026-12-11. |
| Q13 | O54 (O32) | Profilmenyn → Settings → Voice | (a) Vilka röstlägen listas ("Live", "Advanced", "Standard"), ordagrant, och vilket är valt? Byt inte. (b) Läs av igen efter 2026-12-11, då Advanced och Standard ska vara borta. Röstens träningsreglage frågas redan i Q1 (c); röstartikeln (O54) anger "Include your audio recordings" under Data controls. |

## 4. Sidkartan

Guiden blir ungefär 25 sidor i samma form som Copilot- och Apple-guiderna. Varje sida har en
ägare, alltså den eller de poster den vilar på. Sidan 8 och funktionssidorna 11–16 hänger på
dina beslut i avsnitt 5.

| sida | vad sidan bär | poster |
|---|---|---|
| 1 | Omslaget: titeln *ChatGPT for educators*, underrubriken, tre ordpiller ur de sex funktionerna, byline och månad | titeln (O00 i vaktblocket); pillerna: beslut 1 |
| 2 | Innehållsförteckningen | ingen post; sidnumren kontrolleras av testsviten (`scripts/tests/test_guide_toc.py`) |
| 3 | Del 1, öppnaren *Get started*: foto 1 och en ingress om de tre vägarna till ett konto | O27, O14 |
| 4 | Vilket ChatGPT använder du? De tre vägarna (eget konto, via skolan, via ett nationellt avtal) och hur läsaren ser vilken hen är på: profilmenyn, "Personal" eller skolans arbetsyta, planens namn | O27, O28 (Q2, Q3) |
| 5 | Väg 1, eget konto: Free, Go, Plus och Pro, vad de ger, annonser på Free och Go, och att träning enligt OpenAI är påslagen som standard på Free, Plus och Pro (för Go anger källan inget standardläge) | O01–O04, O30, O41 |
| 6 | Väg 2, via skolan eller huvudmannen: Edu, Business och Enterprise. Ingen träning som standard, administratören bestämmer hur länge data sparas, och i Business kan administratören läsa samtalen | O05–O07, O25, O26, O47 |
| 7 | ChatGPT for Teachers: finns bara för verifierad personal i amerikanska K–12-skolor, gratis till juni 2028 (daterat), inte för elever, skydd som OpenAI kallar "FERPA-aligned". Utanför USA går vägen via skolan eller ett nationellt avtal (sidan 8) | O08–O13 |
| 8 | Väg 3, nationellt avtal: de länder du väljer, daterade, och frågan att ställa till skolan för den som inte hittar sitt land | O14–O18 (beslut 2) |
| 9 | Inställningarna att ändra först: "Improve the model for everyone", röstens "Include your audio recordings", minnet och tillfällig chatt | O29, O32, O34–O36 (Q1, Q4, Q5) |
| 10 | Del 2, öppnaren *Work smarter*: foto 2 | de sex funktionsposterna |
| 11 | Projects, med en ruta om custom GPTs som historik: de pensioneras, och plugins och projekt tar över | O48; rutan O62–O64 (läses om) |
| 12 | Bildgenerering (ChatGPT Images), med Choosewise-rutan: Visual codes och Study codes med sina två adresser | O50, O73 |
| 13 | Study mode, skrivet "Study" och @study | O51 (O52 förbjuden) |
| 14 | Deep research, med förbehållet att den inte finns i alla länder | O53 |
| 15 | Röst (ChatGPT Voice). Avsnittet utgår från läget Live | O54 (läses om) |
| 16 | Plats 6: minnet eller flashcards, efter ditt val | O55 och O36, eller O74 |
| 17 | Överblick: var det läraren skriver hamnar, funktion för funktion, på ett eget konto och på ett skolkonto | O48, O50, O51, O53, O54, plats 6, O29–O30 |
| 18 | Del 3, öppnaren *Data and the rules*: foto 3 | O29–O47 |
| 19 | Träning och radering: standardläget enligt OpenAI, att tumme upp eller ned kan skicka hela samtalet till träning, att det som redan använts för träning inte kan raderas i efterhand, tillfällig chatt och export | O29–O31, O34, O37–O39 |
| 20 | Elevdata: avidentifiera innan du skriver, och vad varje kontotyp gör med det du skriver om en elev | O12, O25, O26, O38, O41 |
| 21 | Elevernas egen användning, en sida: 13 år eller landets gräns, förälders tillåtelse under 18, med barn under 13 ska en vuxen sköta själva användningen, föräldrakontroller och åldersbedömning. Hänvisning till kurserna 09–10 *AI lessons for students* i communityt, utan adress | O42–O47 (Q7, Q8) |
| 22 | EU AI Act, kort: artikel 4 och förbud 1–8 sedan februari 2025, de fyra risknivåerna och högrisk i utbildning från december 2027 | O70–O72 |
| 23 | Rutan *three things to check where you work*: vilket konto du har, vem som kan läsa det du skriver och vad som gäller för eleverna | O25–O27, O47 |
| 24 | FAQ: frågor lärare ställer, var och en mot sin post, till exempel om det finns en gratis lärarversion, om raderat är raderat, om man fortfarande kan bygga en GPT och vilken modell man ska välja | bland andra O08, O10, O38, O40, O63, O68 |
| 25 | Om guiden: bion, signaturen och licensen | licensen (O00 i vaktblocket); bion: beslut 8 |

Quick starten (två sidor) följer samma karta: sidan 1 har de sex funktionerna i en mening var,
och sidan 2 har fem uppgifter att prova i dag, varningsrutan, en rad om Visual codes och Study
codes, en pekare till guiden och licensraden.

## 5. Besluten du fattar

**Beslutat 2026-12-05:** Johan valde förslaget i beslut 1–7 och 9, alltså minnet på plats 6 och
specens tillägg (§9 i specen). Beslut 8 fattades för sig: ingen bio.

### Beslut 1. De sex funktionerna i Del 2

Inventeringens förslag:

1. **Projects.** Finns på alla planer, även Free, och OpenAIs eget exempel handlar om
   klassmaterial.
2. **Bildgenerering (ChatGPT Images).** Finns på alla planer, och här står Choosewise-rutan med
   Visual codes och Study codes.
3. **Study mode.** Finns på alla planer, är byggt för lärande och kopplar till sidan om
   elevernas egen användning.
4. **Deep research.** Begränsad på Free och Go, utökad på Plus. Finns inte i alla länder, och
   det måste stå.
5. **Röst (ChatGPT Voice).** Avsnittet utgår från läget Live, eftersom Advanced och Standard
   ska försvinna 2026-12-11.
6. **Minnet.** Den funktion som mest direkt avgör vad som blir kvar av det läraren skriver.

Canvas faller bort, eftersom den är ersatt och dess hjälpartikel borta (O49).

**Det öppna valet gäller plats 6.** Alternativen till minnet:

- **Flashcards** (O74): finns på alla planer sedan september 2026, har en egen hjälpartikel och
  gör ett ämne eller lärarens egna anteckningar till kort att öva på. Passar både läraren som
  förhör klassen och eleven som pluggar. Ingen källa har ett eget avsnitt om var datan tar vägen.
- **Appar**, till exempel Google Drive (O59): tillgången varierar med region, och data går vidare
  till en tredje part med egna villkor.
- **Writing blocks**, det som ersatte canvas (O49): har ingen egen hjälpartikel, och Q10 får visa
  om det går att peka på.

Blir minnet inte en av de sex står det ändå bland inställningarna i Del 1. Säg också till om
någon av de fem första ska bytas. De tre ordpillerna på omslaget väljs ur de sex.

### Beslut 2. Vilka länders nationella avtal guiden nämner

Inventeringens förslag:

- **Estland** (O15): ja, daterat. Programmet ger lärarna en betald ChatGPT-version, men
  avtalet med OpenAI löper ut i februari 2027, en ny leverantör upphandlas, och samtalshistoriken
  följer inte med vid ett byte. Estland är ditt exempel, men också det exempel som åldras först.
- **Kazakstan** (O17): ja. Ministeriet och OpenAI säger samma sak: kostnadsfria ChatGPT
  Edu-licenser till 100 000 lärare i förskola, skola och yrkesutbildning. Det är det mest
  entydiga exemplet.
- **Grekland** (O16): bara som exempel på en pilot i 20 gymnasieskolor, utan startår.
- **Slovakien** (O18): bara som exempel på ett statligt erbjudande med flera leverantörer, där
  rektorn väljer upp till tre verktyg åt varje anställd: ChatGPT, Mistral och, i mån av
  tillgång, Gemini eller Copilot. Inte som ett ChatGPT-avtal.
- **Inte:** Indien, Jordanien, Italien, Trinidad och Tobago, Förenade Arabemiraten och Singapore
  (O19–O24).

Oavsett urval skrivs exemplen så att guiden inte blir fel när ett nytt land tillkommer, och den
som inte hittar sitt land får frågan att ställa till sin skola.

### Beslut 3. Slutdatumet för ChatGPT for Teachers

**Förslag:** guiden skriver "free through June 2028", daterat och med OpenAIs hjälpartikel som
källa, aldrig juni 2027 (O10, O11). Det står också att planen bara gäller i USA.

### Beslut 4. Hur träningens standardläge beskrivs

Till skillnad från Claude-guiden finns här en primärkälla som säger det rakt ut: på privata
konton med Free, Plus och Pro är delning för träning påslagen som standard (O30), och ingen läst
källa säger emot. **Förslag:** guiden skriver att delningen är på som standard *enligt OpenAI*,
med källan, och säger ändå åt läsaren att kontrollera sitt eget reglage. Alternativet är att bara
ge vägen och etiketten, utan att nämna standardläget.

### Beslut 5. Priserna

Go-priset vilar bara på lanseringsinlägget från januari 2026, prissidan visar lokal valuta, och
Pro bytte nyss prisbild (O02, O04). **Förslag:** guiden nämner planerna utan belopp och hänvisar
till prissidan. Alternativet är amerikanska belopp med datum och källa.

### Beslut 6. Modellnamnen

Versionsnumren har ändrats flera gånger i höst, och källorna är inte överens om Free (O68, O69).
**Förslag:** guiden namnger inga modeller eller versionsnummer. Den talar om modellväljaren och
tankenivån, med de etiketter Q11 visar, och låter läsaren se efter på sitt eget konto.

### Beslut 7. Namnet på studiesidan

Sidans egen titel är "Visual codes for studying", sajtens meny säger "Study Codes" och specen
"Study codes" (O73). **Förslag:** "Study codes" med gement c, som i specen och som
Visual codes, i både guiden och quick starten. Menyns versala C följs alltså inte.

### Beslut 8. Bion

**Beslutat 2026-12-05: ingen bio.** Guiden bär Choosewise-varumärket, som Copilot-, Apple- och
Gemini-guiden. Underlaget nedan står kvar som det var.

Specen säger att bion är systerguidernas, men ingen av de tre produktguiderna har någon:
Copilot-, Apple- och Gemini-guidens avslutning består av ett citat, signaturen och licensen
(Gemini har dessutom en rad om att guiden skrivits med hjälp av AI). Den enda bion med dina
28 år står i elevguiden, som en notis i inledningen ("Johan's note"). Frågan är alltså om
ChatGPT-guiden ska ha en bio över huvud taget, och med vilka ord. Två formuleringar finns:

- **Elevguidens**, ordagrant: "After 28 years working in and with schools — 10 as a teacher, 7 as
  a school leader and 11 in educational leadership roles".
- **Specens** (§6): "28 år, varav 10 som lärare på högstadiet, 7 som skolledare och 11 i EdTech, i
  dag egen konsult". Ingen guide har den på engelska. Närmast kommer sajtens dolda metadata om
  dig: "28 years in schools (10 as teacher, 7 as school leader, 11 in EdTech)".

**Förslag:** en kort bio på avslutningssidan med elevguidens formulering. Den står redan i en
guide i serien, och den kallar inte Advania-åren för EdTech, i linje med att du på svenska
beskriver dem som utbildningsansvarig. Vill du att bion också nämner högstadiet eller att du i
dag är egen konsult, behöver jag din engelska formulering. Alternativet är ingen bio alls, som i
de tre produktguiderna.

### Beslut 9. Ett tillägg till specen

Specen bär tre uppgifter som inventeringen visat vara inaktuella:

- att Study mode heter "Study and learn" (§5.1; i dag "Study", O52);
- att två av reserverna heter "ChatGPT agent" och "connectors/appar" (samma rad i §5.1; i dag
  ChatGPT Work, O57, och appar under Plugins, O59 och O60);
- att nya GPTs inte har kunnat skapas sedan omkring 2026-09-25 (§3; det var ett planerat datum
  för Enterprise och ersattes av 2026-10-26, O65).

**Förslag:** specen får ett tillägg med alla tre rättelserna, och med dina beslut 1–8, när du
har svarat, så att runda 2 inte ärver de gamla formuleringarna.

## 6. Det runda 2 börjar med

1. **Omläsningen.** Fem poster hänger på datum som infaller den 11 december: röstlägena (O54),
   pensioneringen av custom GPTs, att nya inte kan skapas och flytten till plugins (O62–O64) och
   GPT Store (O67). De läses om ordagrant den dagen eller senare, och guiden beskriver hur det blev,
   inte vad som var planerat. Q12 och Q13 ber dig titta igen efter samma datum.
2. **Dina svar på Q1–Q13** förs in i inventeringen som egna iakttagelser, med datum. (Gjort
   2026-12-05, även Q14 och Q15.)
3. **Fotona.** Tre nya foton till del-öppnarna, i systerguidernas varma skrivbordsstil, utan
   ChatGPT:s gränssnitt, logotyper eller läsbar text. OpenArt först om månadens krediter räcker,
   annars den billigaste av Tein, kie och fal med rätt modell. Du godkänner dem innan de läggs in.
4. **Bion.** Ingen av de tre produktguiderna, Copilot, Apple Intelligence och Gemini, har en
   bio, så det finns ingen att hämta. Skelettets avslutning har bara signaturen och licensen.
   Runda 2 skriver in bion med de ord du väljer i beslut 8, eller låter bli om du väljer bort
   den. (Beslutat 2026-12-05: ingen bio. Avslutningen behåller signaturen och licensen.)
5. **Om mer än två veckor går.** Börjar runda 2 mer än två veckor efter att runda 1 är klar,
   läses posterna om planer, priser och funktioner om innan de skrivs in (spec §7.2). Räknat
   från i dag, den 4 december, gäller det om runda 2 börjar efter den 18 december.

**Att hålla i minnet under runda 2:**

- **Rundan är klar först när testsviten visar 0 xfailed.** Så länge en PDF står på listan över
  väntade fel räknas dess fel inte, och ett förbjudet påstående som skrivs tillbaka i den
  PDF:en syns då inte.
- **Platshållarna måste bytas.** Fotona och omslagets tre ordpiller byts ut, och datumstämpeln
  "December 2026" ska visa månaden för den slutliga renderingen. Ingen kontroll tvingar fram
  det.
- **Quick startens sidantal skrivs med "Guide".** Påståendet om guidens sidantal måste
  innehålla ordet "Guide" med versal, till exempel "The 25-page ChatGPT Guide". Annars slår
  kontrollen larm.
- **Facit ändras när fotona kommer.** Facit registrerar i dag platshållarbilderna som
  1600 × 357 pixlar, beskurna i layouten. Riktiga foton kan ge andra mått, och då är en
  ändring i facit väntad.
- **Förbudsraderna behöver en gemensam linje innan prosan skrivs.** O57 och O67 smalnades av
  så att historiska omnämnanden går igenom, men O66 (*build your own GPT*) stoppar fortfarande
  en mening som "you can no longer build your own GPT". Du eller runda 2 väljer linje, till
  exempel att O66 i stället stoppar `chatgpt.com/create`.

## 7. Utanför den här rundan

**AI Act-förbud 9 gäller sedan 2026-12-02.** Förbudet avser AI som skapar sexuellt innehåll
utan samtycke eller övergreppsmaterial. Kommissionens sida, uppdaterad 27 november 2026, säger att
förbudet är "applicable from 02 December 2026"; när Claude-inventeringen läste den i oktober stod
det att förbudet skulle träda i kraft i december. De publicerade systerguiderna kan alltså bära
en formulering i framtidsform, eller säga att alla förbud gäller sedan februari 2025, och bör ses
över, men inte i den här rundan.
