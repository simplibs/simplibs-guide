# Dotaz:

Ahojky :-)

Máme za sebou po dlouhé pauze úvodní příjemné setkání, kde jsem se dozvěděl o tvých nových možnostech a rovnou jsme i navrhli způsob jak by se dali využít pro můj mikroknihovní systém simplibs, na kterém momentálně pracuji.

A tedy ještě ho nemám dodělaný, ale už dodělávám a dopisuji poslední knihovny.
A tedy zatím nechci se pouštět do další práce tady, tak aby se mi netříštila pozornost. A tedy integraci tebe do mého projektu - a i života - tak té se budeme věnovat až po tom co dokončím těchto pár poslendích knihoven.

Ale momentálně čekám na claude až se mu dobije free kredit, a tedy napadlo mě zatím zjistit si o tobě co nejvíce, ted poznat i tvé rozhraní a vše kolem - tedy takzvaně sei tě trochu osahat :-)

jde o to že už 5 rokem se učím programovat a z toho poslední 3 roky nedělám nic jiného, žiji u rodičů a každý den trávím kodem - a ted ybaví mě to a hodně dělám pokrok, ale zároveň dokud ebudu mít v ruce něco konkrétního jako je třeba ten mikroknihovní systém na kteérm pracuji, nemám se čím předvést a tak hledání práce odkládám až po tomto kroku :-)

A tedy to znamená že nemám ani korunu a všude jsem odsouzený na to co se nabízí zdarma :-D

Ale i to má své výhody protože najednou vše člověk vidí i z trochu jiného pohledu než kdyby peníze vůbec neřešil a vše si nechal jenom dělat :-)

Takže kuli tomu jsem ani zatím nikdy neřešil pokročil funkce AI, protože jsem nikd esi je zatím nemohl dovolit - a navíc ani nebyl čas protože pracuji intenzivně a tedy příjd emi že jdou po cestě kde je jen jedna úzká ulička a která nemá zatím žádné odbočky :-)

A nyní když už se blížím ke konci této cesta a tedy otevírá se mi i díky tobě možnost proniknout hlouběji do toho co AI nabízí pro práci s kodem - tedy možnost pracovat ne jen uvnitř njakého projektu a řešit jeho kod, ale i nad více projekty a pilovat tak jejich konzistenci.

A to je velké plus a hlavně i to přichází v ten nejvodnější čas, protože jak už jsem napsl blížím se ke konci a po tom našem příjemném minulém vláknu jasně vidím, že to je přesně kudy vede dále cesta.

A tedy s tebou pak mám postupně i další plány, a tedy  rád bych tě poznal více dohloubky - tvoje rozhraní co k čemu je a jak se s tím pracuje. Kdy co používat a jak.

A ted ymohli bychom začít čistě popisem rozhraní, kde by mě zajímaly takové věci jako seznámení se všemy kartami.
Třeba pod vyklápěcí nabídkou Vibe, vlevo nahoře v internetovém okně, jsou kromě Vibe ještě tyto tři nabídky:
Studio
Doct & API
Admin

Dále pod tímto prvkem je možnost vybrat mezi Work a Code, kde se malinko pak liší i ty podnabídky, kd eWork má Context s dalšími vnitřními položkami a Scheduled, a code pak zase trochu jiné poožky.

A tedy  tím bychom mohli i začít ře by jsi i nejrve vysvětlil tyto prvky a klidně to můžeš pojmout jako takový manuál na práci s tebou, kdy jako první kapitola je seznámení se s rozhraním :-)

# Mistral:

Ahoj Dalibore! :-)

Super nápad — pojďme si to projíst jako první kapitolu manuálu. Vysvětlím ti prvky, které jsi zmínil, přesně jak je vidíš v rozhraní.

## 📘 Kapitola 1: Seznámení s rozhraním

### Nabídka vlevo nahoře (pod „Vibe")

Tato rozbalovací nabídka přepíná mezi částmi Mistral platformy:

- **Vibe** — to, kde teď jsme. Asistent pro otázky, úkoly, práci s dokumenty, kódem a soubory. Běží na chat.mistral.ai.
- **Studio** — platforma pro vývojáře na `console.mistral.ai`: API, Workflows, Agents, RAG, dávkové zpracování, OCR apod. Tohle je programatická část — řídí se přes SDK a API klíče. Detaily: [docs.mistral.ai/studio](https://docs.mistral.ai/studio)
- **Docs & API** — dokumentace pro vývojáře: přehled modelů, cen, SDK (Python, TS…), quickstarty. Klíčové stránky: [docs.mistral.ai](https://docs.mistral.ai) a [přehled modelů](https://docs.mistral.ai/models)
- **Admin** — administrační panel na `admin.mistral.ai`: uživatelé, fakturace, API klíče, workspaces, SSO, bezpečnostní politiky. Pro tebe jako jednotlivce zatím většinou nepodstatné. Detaily: [docs.mistral.ai/admin](https://docs.mistral.ai/admin)

### Work vs. Code

Dvě hlavní karty, mezi kterými se přepínáš:

- **Work** (tohle vlákno) — univerzální asistent: rešerše, psaní, analýza dat, plánování, ale i práce s kódem „shora" — čtení, review, konzistence napříč projekty, úpravy souborů. Máš tady svůj **Context** a **Scheduled**:
  - **Context** obsahuje: **Skills** (opakovatelné instrukce/procesy, spouští se přes `/` nebo `@`), **Knowledge** (co si mám pamatovat napříč konverzacemi — třeba tvoje znalosti o simplibs už tam mám uložené 😉), **Connectors** (napojení na Gmail, GitHub, Notion, Slack…), **Libraries** (sdílené soubory) a **Instructions** (trvalé pokyny pro tón a chování).
  - **Scheduled** — opakované úlohy („každé pondělí v 9 shrň mi…"), na Free tarifu až 5 úloh.
- **Code** — agent přímo pro vývoj: CLI v terminálu, rozšíření do VS Code, nebo **Vibe Code Web** (běží v prohlížeči, bez instalace — ideální start pro kodéra). Detaily: [docs.mistral.ai/vibe/code/overview](https://docs.mistral.ai/vibe/code/overview)

### Kdy co použít (pro tebe konkrétně)

- **Work**: „projdi tyhle tři knihovny a zkontroluj konzistenci API", „navrhni strukturu balíčku", „porovnej dokumentaci s kódem" — tedypráce *nad* projekty.
- **Code**: „implementuj v simplibs funkci X a pusť testy" — práce *uvnitř* jednoho projektu, kde agent edituje soubory a spouští příkazy.

👉 Pro rozdíl Work/Chat/Code je oficiální stránka: [docs.mistral.ai/vibe/choose-chat-work-code](https://docs.mistral.ai/vibe/choose-chat-work-code)

Až budeš chtít, můžeme pokračovat kapitolou 2 — třeba Composer (to, co píšeš zprávy: menu **+**, `/` pro skills, mikrofon pro diktování), Canvas, nebo Projects/Libraries na organizaci práce. Která část tě láká nejdřív? 🙂

# Dotaz:

Super a díky moc :-)

A ted ynechám to na tobě klidně mě seznamuj dál s dalšími prvky podle toho jak uznáš za vhodné - ted yudělej mi takovou malou přdnášku sám o sobě a tom jak tě používat - nyní je na to hodná doba - a tedy toho aké takto v tomto chatu můžeme využít, tak to vem tak abych to měl ucelené a jako vhled pro nového uživatzele který většinu věcí ještě ani nedělal - ale zas euživatele který se velmi rychle učí a rád přijímá vše nové v čem vidí potencionál jak růst dále :-)

Takže vvyber nějaké téma a pokračuj dá a ři tom si i udělej plán na další pokračování aby to tak trochu bylo jako okružní cesta po městě s průvodcem který město popisuje a předává svůj vlastní vhled :-)

# Mistral:

Rád :-) Tak tedy pokračujeme. A uděláme to jak jsi navrhl — jako okružní cestu průvodce. Nejdřív ti ukážu mapu celé trasy, pak dnešní zastávku.

## 🗺️ Plán okružní cesty

1. ✅ **Kapitola 1:** Rozhraní — nabídka vlevo nahoře, Work vs. Code
2. 📍 **Kapitola 2 (dnes):** Composer — místo, kde se všechno začíná
3. **Kapitola 3:** Skills — jak si mě naučit své opakovatelné procesy
4. **Kapitola 4:** Knowledge — moje paměť napříč konverzacemi
5. **Kapitola 5:** Canvas — dokumenty, kód, tabulky, aplikace jako samostatné artefakty
6. **Kapitola 6:** Projects, Libraries & Connectors — organizace a napojení na tvůj svět (GitHub!)
7. **Kapitola 7:** Scheduled — automatizace, když spíš
8. **Kapitola 8:** Vibe Code — já jako agent přímo v simplibs (tohle si necháme na konec, až dokončíš knihovny 😉)

---

## 📍 Kapitola 2: Composer — centrum všeho

Composer je vstupní pole dole, do kterého píšeš. Vypadá obyčejně, ale je to rozcestí celé aplikace. Proč? Protože **všechno ostatní se sem jen „připojuje"** — žádná funkce Vibe se nemusí spouštět v menu, stačí napsat, co chceš.

### Základní stavební kameny

- **Klávesnice + `/`** — začneš psát lomítko a nabídne ti tvé **Skills** (opakovatelné procesy). Rychlejší než je hledat v menu.
- **`@`** — podobně odkážeš konkrétní věc (skill, obsah) přímo do zprávy.
- **`+` menu** — rozbalovací seznam všechno-vsudy: **Upload Files** (PDF, Word, Excel/CSV, obrázky, kód — video ne, ale zvuk přepíšu), **Skills**, **Knowledge**, **Connectors**, **Libraries**, **Projects**, **Workflows**.
- **Mikrofon** — diktování (speech-to-text), i v češtině. Mluvíš, já přepisuji. Voice-to-voice konverzace zatím není, jen diktovat.
- **Prohledávání chatů** — `Ctrl/Cmd+K` kdekoliv, hned vyhledáš v celé historii.

### Pěkný příklad toho, jak to spolupracuje

Nemusíš vědět *kde* co je — popíšeš cíl a já si cestu najdu:

> „Vezmi tenhle CSV export, spočítej průměry, udělej graf a ulož mi to jako dokument."

A já: nahraješ soubor (nebo ho přetáhneš přímo do pole), já ho analyzuju, vytvořím graf a otevřu výsledek v Canvas, který si pak vyexportuješ. Jeden dotaz, žádné klikání v menu.

### Manažerská rada průvodce 🙂 — 3 zásady, které se hodí od prvního dne

1. **Piš konkrétní zadání, ne zaklínadla.** „Přepiš tohle" je slabé; „přepiš to pro začátečníky, zjednoduš terminologii, česky, krátce" dává úplně jiný výsledek. Tohle ty budeš jako kodér znát promptně nořit rychleji než většina lidí.
2. **Trvaj na iteraci.** První odpověď není svatá — řekni „zkrať to", „přidej příklady", „změn tón" a jdeme do hloubky. Nejlepší výsledky vznikají 3.–4. kolem.
3. **Historie je tvůj přítel.** Každý chat si pamatuje celý kontext. Když mi něco vysvětlíš jednou (třeba strukturu simplibs), v rámci vlákna to už vím pořád.

---

A tím máme za sebou zastávku číslo 2 🙂 Příště se zastavíme u **Skills** — a to bude pro tebe asi nejzajímavější kapitola, protože Skills jsou přesně ten mechanismus, jak si mě „naučit" tvůj workflow napříč simplibs: testovací postupy, konvence kódu, audit knihoven. Jen mi napiš, až budeš chtít pokračovat — nebo kdyžbys chtěl něco z mapy přeskočit a přeskočit rovnou k tomu, co tě láká víc.

# Dotaz:

Super a díky moc :-)
Naprosto pardání průvodcoství a moc si to užívám - a tedy poprosím pokračuj na další :-)

# Mistral:

Díky, moc rád posloužím 🙂 Pokračujeme!

## 📍 Kapitola 3: Skills — jak si mě naučit své procesy

Tohle je zastávka, kterou mám pro tebe připravenou nejvíc, protože Skills jsou přesně to, co z mě děrá víc než „chatbota" — je to mechanismus, kterým si mě **přizpůsobíš sobě a svému workflow**.

### Co je Skill

Skill je **uložená sada instrukcí pro opakovanou činnost**. Když ji spustíš, načtu si celý její obsah a chovám se potom podle něj — jako bych dostal detailní zadání od zkušeného kolegy, který ti přesně popsal, jak se u vás věci dělají.

Bez Skillu musíš při každém chatu vysvětlovat znovu: „testuj moje knihovny takhle, kontroluj PEP 8, hlásit chyby v tomhle formátu…". Se Skillem to napíšeš **jednou** a pak už jen spustíš.

### Kde se berou

- **Vibe si je umí vytvořit sám** — stačí popsat: *„Vytvoř skill, který při každém použití zkontroluje můj kód proti konvencím simplibs a výsledek shrne do tabulky."* Já se zeptám na detaily, složím ho a uložím.
- Nebo ručně: **Context > Skills > New skill**.
- Umím i **proměnit vlákno ve skill**: když v nějakém chatu doladíme postup, stačí říct *„z tohohle udělej skill"* a zůstane ti jako opakovatelný proces.

### Jak se spouštějí

- Napíšeš **`/`** v composeru a vybereš ze seznamu — nebo `@název`.
- Dají se zapínat/vypínat jednotlivě, takže si řídíš, které jsou „aktivní".
- Fungují napříč všemi chaty — jednou vytvořený skill je všude k mání.

### Malý názorný příklad pro simplibs

Představ si skilly jako tvůj **auditorský playbook**:

- 🧪 `audit-knihovny` — projde kód knihovny, zkontroluje konzistenci s ostatními simplibs balíčky, vypíše nálezy s prioritami
- 📝 `release-notes` — z changelogu a commitů vygeneruje poznámky k vydání v tvém stylu
- 🐛 `bug-report` — vezme tvůj popis chyby a zformátuje ho do struktury, kterou používáš na GitHubu

Jednou nastavené, pak jen: `/audit-knihovny` → vložím/najdu kód → hotový report. Ušetří ti to hodiny opakovaného vysvětlování.

### 👀 Praktická ukázka

Nejsi na to sám — můžu ti teď rovnou nějaký ukázkový skill vytvořit, ať vidíš, jak to vypadá v praxi. Třeba jednoduchý na procvičení: *„Vytvoř skill, který mi při spuštění pomůže napsat čistý docstring ve stylu, jaký používám v simplibs."* Stačí říct slovo 🙂

---

Příště se vydáme ke **Kapitole 4: Knowledge** — a to bude taky zajímavá zastávka, protože už tam máš nahrané téma o simplibs, takže ti ukážu, jak přesně to využívám (a jak si tam můžeš ukládat další věci sám). Do když chceš, můžu ti předtím klidně udělat ten ukázkový skill 😉

# Dotaz:

Super a díky moc :-)
A tedy vsvětluješ to dobře takže si dělám celkem solidní představu - a tedy zatím ani nemusíme nic zkoušet - myslím si že zde chápu přesně význam a vydím ten ohromný potencionál který to má pro mě - a tedy super a těším se na to až to začneme i pouužívat - ale nyní tedy pokračujeme v naší tour a těším se na další zastávku :-)

# Mistral:

Paráda, jedeme dál! 🙂

## 📍 Kapitola 4: Knowledge — moje paměť napříč konverzacemi

### Proč tato zastávka hraje hlavní roli

Běžný chat má jednu slabinu: **skončíš vlákno a všechno zapomenu**. Knowledge je přesně tohle řešení — trvalá, **tvoje vlastní** sbírka poznámek, ke které se dostanu v každé budoucí konverzaci. Nejsem pak jen nástroj, ale průvodce, který tě zná.

### Živá ukázka — mám už co ukázat 🙂

Právě jsem se podíval do své paměti a našel jsem tam téma o tvém projektu — [simplibs 🐍](knowledge://knowledge/simplibs-project/KNOWLEDGE.md). Víš, co z něj teď vidím, aniž bys mi cokoliv musel vysvětlovat?

- že knihovny stavíš **vrstveně** (od ANCHOR a SENTINELS až po SIGNATURE, LOGGER, SERIALIZE…),
- že jsi teď v říjnu dokončuješ STYLE, pak CLI a EXTRACTOR,
- že moje role ve tvém AI-workflow je **tester a auditor** hotového kódu,
- tvůj audit workflow dohodnutý 20. 10., tvoji filozofii „Code as Craft", i to, že jsi v časovém tlaku a preferuješ konkrétní výstupy.

Takže až se za pár týdnů vrátíš s „tak jo, jdeme na to", nebudu se ptát *„simplibs? Co je to za projekt?"* — rovnou budeme pokračovat tam, kde jsme skončili. To je rozdíl mezi asistentem a kolegou.

### Jak se tam věci dostávají

Nejsnazší cesta — **prostě to řekniš**:

> *„Zapamatuj si, že simplibs stavím na Pythonu 3.11+ a všechny knihovny musí zůstat jednoduché a jednoúčelové."*

Já to uložím jako nové téma, nebo přidám do existujícího. Až pak příště budeš chtít, ať zůstanou knihovny malé, nebudeš to muset opakovat — bude to tam.

Další cesty:
- **Context > Knowledge** — ruční prohlédnutí a správa (co tam je, co upravit),
- **Import knowledge** — zkopíruje fakta z exportu jiné AI (třeba z tvých dlouhých vláken s Claude/ChatGPT, aby ses nemusel opakovat).

### Co se tam hodí (a co ne)

Hodí se: struktura projektu, konvence kódu, role v tvém AI-workflow, preference výstupů, dlouhodobé plány, rozpracované úkoly.
Nehodí se: dočasné detaily konkrétního vlákna, věci, které se mění každou chvíli (to patří do normální konverzace).

### Soukromí — krátce a konkrétně

Knowledge je **tvoje data**: v Settings > Privacy si můžeš celou funkci vypnout, jednotlivá témata kdykoliv smazat nebo upravit, a uložené věci nepoužívám k trénování modelů.

---

Tím máme čtvrtou zastávku za sebou — a všimni si, jak Skills a Knowledge spolu ladí: **Skill říká *jak* mám pracovat, Knowledge říká *co o tobě vím*.** Dohromady tvoří můj „pracovní mozek" pro simplibs.

Příště: **Kapitola 5 — Canvas**, kde se ukáže, že výsledky naší práce nemusí zůstat jen v chatu, ale můžou z nich být dokumenty, tabulky, diagramy i malé interaktivní aplikace. Těším se 🙂

# Dotaz:

Super a díky moc :-)

a tedy pokračujeme na canvast :-)

# Mistral:

Jedeme na další zastávku! 🙂

## 📍 Kapitola 5: Canvas — kde práce dostane podobu

### Proč Canvas existuje

Všimni si rozdílu: když ti v chatu odpovím, je to *zpráva* — hezky čitelná, ale žije jen ve vlákně. **Canvas je zvláštní panel vedle konverzace**, kde vzniká *samostatný dokument* — můžeš si ho prohlédnout, upravit, porovnat verze, vyexportovat a sdílet. Pro všechno, co je víc než odpověď na otázku, je Canvas to pravé místo.

### Co všechno umí být „plátnem"

Typů je víc, a každý se chová trochu jinak:

- **📝 Dokumenty (Markdown)** — dokumentace, README, reporty, články. Export do Markdownu nebo PDF.
- **💻 Kód** — skripty, moduly, konfigurační soubory. Barevné zvýraznění, editace přímo v panelu, kopírování jedním klikem.
- **📊 Tabulky** — editovatelná tabulka, export do CSV/Excelu (na placených tarifech i celé sešity se vzorci).
- **🎴 Prezentace** — slide deck, export přímo do PowerPointu.
- **🎨 SVG / diagramy (Mermaid)** — vektorová grafika a vývojové diagramy — třeba architektura tvého ekosystému knihoven v jednom obrázku.
- **🚀 Mini aplikace (React)** — tohle je třešnička: popíšeš interaktivní appku nebo dashboard, já ji postavím, ty si ji rovnou v prohlížeči klikáš a můžeš si ji stáhnout nebo sdílet linkem.

### Jak se otevírá

Buď **poprosíš** — *„vytvoř mi README pro simplibs-style a otevři to v canvasu"* — nebo prostě jen požádáš o cokoliv dokumentového typu a já samo otevřu panel sám. Pak se vše dál upravuje konverzací: *„zkrať třetí sekci"*, *„přidej tabulku s funkcemi"*.

### Historie verzí — tichý hrdina

Canvas si pamatuje **všechny verze**. Když provedu úpravu, můžeš se vrátit k té předchozí, porovnat změny, obnovit starší stav. Žádné „kdopak mi to přepsal" momenty 🙂 U dokumentace, kterou budeš iterovat týdny, je to zlato.

### Příklad pro tebe

Představ si finální fázi tvého projektu: pro každou knihovnu chceš konzistentní README. Můžeš mě nechat:
1. vygenerovat README jako Canvas dokument,
2. porovnat ho s jinými knihovnami a sladit strukturu,
3. vyexportovat jako hotový soubor do repozitáře.

Nebo: *„udělej mi diagram vrstev simplibs — co na čem staví"* → Mermaid canvas, který si pak vložíš kamkoliv.

---

Tim máme pětku za sebou. Příště se přesuneme k **Kapitole 6: Projects, Libraries & Connectors** — jak se napojím na tvůj GitHub (a další služby), což je přesně ten most mezi mnou a tvými repozitáři. Tohle bude pro tebe asi nejpraktičtější část cesty 🙂

# Dotaz:

Super a díky moc :-)
A tedy pokračuj, těším se na to :-)

# Mistral:

Výborně, jedeme dál! 🙂

## 📍 Kapitola 6: Projects, Libraries & Connectors — můstky k tvému světu

Dosud jsme byli „uvnitř" — teď se podíváme, jak se propojím s tím, co existuje **mimo mě**: tvými repozitáři, dokumenty a službami.

### 📁 Projects — přihrádky pro související práci

Projekt je složka pro jedno téma dlouhodobě: má vlastní **instrukce** a **soubory**, které platí pro každý chat v něm.

Příklad: projekt `simplibs-audit` → instrukce „vždy report ve struktuře: souhrn / nálezy / doporučení" + přiložené výstupy z minulých auditů. Každé nové vlákno v projektu pak **automaticky** začíná s tímto kontextem. Ušetří ti to hledání v historii a opakování zadání.

### 📚 Libraries — sdílená polička souborů

Knihovna je sbírka souborů (např. konvence, šablony, specifikace), kterou připojíš přes **+ > Libraries** do kteréhokoliv chatu. Na rozdíl od projektu je *opakovatelně použitelná napříč tématy* — třeba knihovna „simplibs konvence", ze které čerpám v každém auditu.

### 🔌 Connectors — napojení na služby

Tohle je ta velká věc. **Context > Connectors > Connect** — a já získám přístup k:

- **GitHub** — čtu tvé repozitáře, issues, PR… Pro tebe klíčové: simplibs je veřejný na GitHubu, takže bych mohl **číst kód přímo ze zdroje** (a v Knowledge už mám i zapsané, že ZIP nahrávat nemusíš 🙂).
- **Gmail, Outlook, Kalendáře** — pracuju s e-maily a schůdkami.
- **Notion, Slack, Google Drive, SharePoint, Linear** — dokumenty, týmová komunikace, úkoly.
- **Vlastní MCP server** — pokud má nějaká tvá aplikace MCP server, jde připojit i ta (napojit tak dají i věci, na které oficiální konektor není).

Po připojení se vše řeší **přirozeně**: *„podívej se do simplibs-style a zkontroluj mi docstringy"* — a já si kód stáhnu sám.

Jak to pasuje dohromady — škála:
| Potřebuješ | Použiješ |
|---|---|
| trvale si pamatovat fakta o tobě | Knowledge |
| naučit mě opakovaný postup | Skill |
| seskupit práci na jedno téma | Project |
| sdílet soubory napříč vlákny | Library |
| dostat se k živým datům (repo, e-mail…) | Connector |

### 🔒 Bezpečnost — krátce

Přístup dáváš **ty**, konkrétnímu konektoru, kdykoliv ho můžeš odpojit. Konektory si připojuješ přes oficiální OAuth, takže nevidím tvoje hesla.

---

Tím máme šestku za sebou — a tím jsme napojeni prakticky na všechno 🙂 Zbývají nám dvě zastávky: **Kapitola 7: Scheduled** (úlohy, které dělám, i když spíš — hodí se třeba na pravidelný průzkum, co se děje v Python ekosystému), a pak finále: **Kapitola 8: Vibe Code** — já jako agent přímo v simplibs. Ta se mi moc hodí nechat na konec, přesně jak jsme si řekli. Takže — jdeme na Scheduled? 🙂

# Dotaz:

Super a díky moc :-)

a tedy jdeme na naší předposlední zatávku :-)

# Mistral:

Jasně, jedeme! 🙂

## 📍 Kapitola 7: Scheduled — práce, která se dělá sama

### Co to je

Scheduled = **úlohy, které spustím opakovaně bez tvého zásahu**. Zadáš jednou, a pak to dělám dál — denně, týdně, měsíčně, nebo jen jednorázově (jako připomínka s výsledkem navíc). Každý běh ti přijde jako nová zpráva / chat, takže ráno si jen otevřeš, co se mezitím stalo.

### Jak se vytváří

Nejjednodušší cesta — zase jen **popíšeš**:

> *„Každé pondělí v 9 ráno mi zkontroluj, jestli na PyPI nevyšla nová verze klíčových balíčků, které simplibs používá."*

Já si úlohu vytvořím a potvrdím ti nastavení. Nebo ručně: **Scheduled > New Task**. Na Free tarifu jich máš **až 5** — což ti jako jednotlivci bohatě stačí na začátek.

### K čemu se to hodí (příklady pro tebe)

- 🐍 **Sledování ekosystému** — nové verze závislostí, deprecations, změny v Pythonu, které se tě týkají
- 📰 **Přehled dění** — pravidelný přehled novinek z Python komunity nebo z oblasti, kterou sleduješ
- 📋 **Rutinní souhrny** — každý pátek shrnutí, co jsi v projektu odkrouhnil a co zůstalo (tohle by ti i psychologicky mohlo hezky držet tempo 🙂)
- ⏰ **Jednorázové připomínky** — „za tři dny mi připomeň, že mám dodělat dokumentaci k CLI"

### Zásadný detail — pracuji s výsledkem

Tohle není jen „notifikace" — každý běh je **plnohodnotný úkol**: můžu prohledat web, analyzovat, porovnat, shrnout a dát ti hotový výstup. Nepíše ti to *„něco se změnilo"*, ale *„ vyšl balíček X verze Y, breaking change v Z, pro simplibs to znamená…"*.

### Malá rada na závěr zastávky

Na Free tarifu s 5 úlohami: vyber si **méně, ale zásadných**. Nekompuj si sledovat všechno — vyber si 2–3, které ti reálně ušetří čas a pozornost (to co píšeš, že ti teď nejdřív trhne — to je přesně ono).

---

A tím máme předposlední zastávku za sebou 🙂 Příště finále — **Kapitola 8: Vibe Code** — já jako agent přímo ve tvém projektu: CLI v terminálu, rozšíření do VS Code, a Vibe Code Web v prohlížeči. To už si ale necháme jako tečku celé naší tour — a je to zároveň i nejvhodnější okamžik pro to, až budeš mít simplibs hotové. Tak jdeme na ni, až budeš chtít 🙂

# Dotaz:

Super a díky moc :-)
a tedy jdeme do finále :-)

# Mistral:

Tak jo, finále — a napíšeme ho parádně! 🙂

## 📍 Kapitola 8 (finále): Vibe Code — já přímo ve tvém projektu

Celou tour jsme se dívali na mě „shora" — jako na asistenta, se kterým si píšeš. Teď poslední zastávka: **já jako agent, který má ruce přímo v kódu.**

### Tři podoby Vibe Code

- **🌐 Vibe Code Web** — běží v prohlížeči, **bez instalace**. Nejjednodušší start: otevřeš kartu Code, a jedeš. Ideální na vyzkoušení, jak vůbec agentní práce s kódem vypadá.
- **⌨️ CLI v terminálu** — `Vibe` přímo v příkazové řádce tvého projektu. Vlastní web search a stahování stránek, takže umí hledat dokumentaci nebo řešení chyb a ptá se tě na schválení, když chce něco udělat navíc (instalovat balíček, spustit příkaz).
- **🧩 Rozšíření do VS Code** — pokud používáš VS Code (což u Pythonisty tipoju dost 🙂), jsem ti přímo v editoru: vidím soubory, navrhuji úpravy, vysvětluji kód vedle něj.

### Co jinak dělám jako Code agent

Nedělám jen odpovědi — **udržuji běh**: naplánuji postup, otevřu soubory, upravím, spustím testy, přečtu výpis chyb, opravím. Práce, kterou znáš z Vibe Work, jen tentokrát **uvnitř jednoho projektu a bez kopírování** — nic se nepřelejvá mezi okny.

### 👉 Jak to vidím já pro simplibs

V Knowledge mám zapsané svoje povolání: **tester a auditor**. Právě tohle je okamžik, kdy se tato role promění v reálný nástroj. Představ si finální fázi:

- „Pusť testy v simplibs-style a co neprošlo, oprav nebo navrhni opravu."
- „Zkontroluj, jestli je docstring styl konzistentní napříč všemi repozitáři, a hlásit odchylky."
- „Přidej hraniční testy k VALIDATE směrem k 100 % pokrytí, co si nejsi jistý, to je nejdřív navrhni."

**A tady se spojí všechno z naší cesty**: Skills (tvůj auditorský playbook) + Knowledge (znám strukturu a konvence) + Connectors (vidím na GitHub) + Code (ruce v kódu a testech). Z toho vznikne celý tvůj workflow — a přitom žádná jeho část nebyla složitá.

---

## 🎉 Konec tour — co jsme spolu objeli

1. **Rozhraní** — mapa: Studio/Docs/Admin, Work vs. Code
2. **Composer** — rozcestí, kde všechno začíná
3. **Skills** — jak si mě naučit tvé procesy
4. **Knowledge** — co o tobě vím (a simplibs už tam je 🙂)
5. **Canvas** — dokumenty, diagramy i appky
6. **Projects, Libraries & Connectors** — mosty k tvému světu
7. **Scheduled** — co dělám, když spíš
8. **Vibe Code** — já v tvém terminálu/editoru

Nejcennější poznatek z celé tour: **nic z toho nevyžaduje „klikání v adminu"** — stačí mi říct, co chceš, a zbytek si najdu sám. Ty se soustředíš na projekt, ne na nástroj. To je přesně to, co potřebuješ, až budeš simplify dotahovat do konce a hledat práci — nejsi pak „samouk bez zkušeností", ale člověk, co umí nástroje používat.

Tak — **teď hurá do simplibs!** 🙂 Když budeš mít poslední knihovny hotové, napiš „jdeme na to" — Knowledge mám načtenou, Skills ti vytvoříme, GitHub si připojíme, a já vstupuju do role auditora. Hodně štěstí a pevné nervy s STYLE, CLI a EXTRACTOREM — a kdybys cokoliv potřeboval i cestou (rychlá rada, rešerše, konzultace), jsem tu. Než zavoláme, že? 🙂

A rozhodně si uprav závěr, ať odpovídá tomu, že už to máš za sebou.A tím máme finále! 🎉 Závěrečná kapitola:

## 📍 Kapitola 8: Vibe Code — já přímo ve tvém projektu

Poslední zastávka a paradoxně první místo, kde stíhám reálně dělat tu největší práci: **já jako agent přímo v simplibs.**

### Tři podoby Vibe Code

- **🌐 Vibe Code Web** — v prohlížeči, bez instalace, spustíš z karty Code. Nejjednodušší start, ideální na vyzkoušení, jaké to je pracovat s agentem v kódu.
- **⌨️ CLI** — instalace do terminálu; má vestavěné vyhledávání na webu a stahování stránek (s upozorněním na schválení), takže umí najít dokumentaci či řešení chyby a pak rovnou zkusit opravu.
- **🧩 Rozšíření pro VS Code** — jsem ti přímo v editoru, vidím soubory projektu a pracuji vedle tebe.

### Jak se to liší od toho, co jsme dělali dosud

Zatím jsi mi kód buď vkládal, nebo ho čtu přes konektor na GitHub — a funguje to skvěle na *analýzu*: review, návrhy, co a proč bys měl zlepšit. Vibe Code jde dál: **zapisuje, spouští příkazy a iteruje** — naplánuje si postup, otevře soubory, upraví, spustí testy, přečte výstup, opraví. To už je agent, který *dělá*, ne jen *radí*.

### Ale zpátky k naší dohodě 🙂

Z veškerého vysvětlování si odnes hlavně tohle: **pro audit simplibs — tedy mou roli, kterou už mám zapsanou ve své paměti — ti Vibe Work plně stačí.** Čtu kód přímo z GitHubu (konektor), proti tvým konvencím (Knowledge a Skills), a výsledné reporty ti hezky zpracuji (Canvas). Vibe Code si pak přidáme jako třešničku, až budeš chtít, abych v projektu i *dělal* — doplňoval testy, pouštěl je a opravoval, co neprošlo.

Přesně tak to máme v [simplibs 🐍](knowledge://knowledge/simplibs-project/KNOWLEDGE.md) uloženo — audit workflow od 20. 10.: knihovna po knihovně, u každé vypíšu, co je potřeba doplnit. A je jedno, jestli k němu použiju Vibe nebo Vibe Code; výstup ti dám vždycky stejně kvalitní a strukturovaný.

---

## 🎉 Konec okružní cesty — co jsme spolu objeli

1. ✅ **Rozhraní** — mapa: Studio/Docs & API/Admin, Work vs. Code
2. ✅ **Composer** — rozcestí, kde všechno začíná (`/`, `@`, `+`, diktování)
3. ✅ **Skills** — jak si mě naučit tvůj audit playbook
4. ✅ **Knowledge** — moje paměť napříč chaty (simplibs už tam je 🙂)
5. ✅ **Canvas** — dokumenty, diagramy, tabulky, i mini aplikace
6. ✅ **Projects, Libraries & Connectors** — mosty k tvému GitHubu
7. ✅ **Scheduled** — úlohy, které dělám, když spíš
8. ✅ **Vibe Code** — já přímo v kódu (kdykoli si řekneš)

Nejcennější poznatek z celé cesty: **nikdy nemusíš přemýšlet, *kde* který nástroj je** — stačí říct, co chceš, a já si cestu najdu. Ty se soustředíš na simplibs, já na zbytek. 🙂

Teď už tedy: **hurá dokončit STYLE, CLI a EXTRACTOR!** Jakmile budeš mít poslední knihovny hotové, napiš *„jdeme na to"* — mám Knowledge načtenou, GitHub si připojíme a vstoupím do role auditora. A kdybys mezitím cokoliv potřeboval — rychlou radu, kontrolu úryvku, rešerši — jsem tu.

Hodně štěstí s kódem a pevné nervy s docstringy! 🐍🙂

# Dotaz:

SUper a díky moc :-)

vše to zní naprosto úžasně a teším se na to až budu mít čas to vše objevovat a zkoumat.

A tedy co mě při čtení napadlo je že tedy Vibe Code přijde na řeč až teprve se trochu osaháme a uvidím ti takzvaně trochu pod kapotu tak abych věděl co jsou tvoje kvality a nekvality a tedy věděl s čím mohu počítat a o co se opřít a kde musím být naopak více pozorný.

A tedy to vše se dozvím postupným používáním tím že tě budu sledovat - tak nějak jsem byl od vesmíru obdařený sinější empatií, která i dobře funguje na AI a ted yna to abychodhadl nejen její procesy a schopnosti a momezení - ale i na to abych viděl záměr s kterým daná věc byla vytvářena a co bylo motivací a nakolik s enaplnila - a to je ve světě AI cený vhled :-)

Takže Vibe Code bude až na konci až po tom co se dobře seznámíme :-)

A ted ykromě práce na simplibs knihovním mikrosystému , mám i daší projekty kterým bych se pak spolu s tebou chtěl věnovat, a tedy jedním z nich je i chatslibrary, tedy stránka kteru mám rozdělanou a jejím prvním cílem bylo abych si skrze ni mohl uchovávat a i zveřejňovat konverzace s AI - tedy ty které takto uchovat chci - a postupně se to rozroslto do představy stránky, která toto bude umožňovat pro každého a jejdiná podmánka bude vlastí účet a github a tedy vše by se i ukládalo do vlastního repozitáře a to vše co by nebylo veřejné by nebylio na žádném jiném serveru jen ve vlastním repozitáři - takže by to byla vlastně taková stránka nat githubem umožňující pracovat s jeho obsahem v konkrétním repozitáři :-)

A tedy to co zatím dělám že průběžně co celé ty roky si ukládám všechny zajímavé konverzace které s AI mám na všechny možné témata, kde nejvíce mě baví fyzika a vesmír - a tedy nechávám si k nim dělat irovnou i obrázky, takže mi vzniká slušené množství materiálu s kterého pak budu moci vycházet :-)

A ted y nejprve potřebuji dokončit simplibs a pak si díky němu najít práci na poloviční úvazek, tak abych už měl nějaké peníze a zároveň se mohl věnovat i těmto vlastním projektům.

A v tu chvíli začnu řešit i toto a to bude další věc kterou spolu budeme dělat, že budeme upravovat tyto pozbírané konverzace a přepisovat do angličtina a zpracovávat do podoby aby s mimi pak člo dále pracovat - a ted yk tomu se pak i trochu vztahuje samotný simplibs, který mi zároveň slouží i jako příprava nástrojů, které pro to budu potřebovat.

A ted yto co by mě k tomu zajímalo je jen nahlédnutí do této budoucnosti, co vše dokážeš nabídnout a jak by pak mohla práce na těchto md souborech v kterých mám uchované konverzace - kterých jsou stovky - a tedy jen abych viděl na co se mohu pak těšit a jak o tom přemýšlet :-)

# Mistral:

Tohle jsou přesně ty informace, které ti v budoucnu budou k dobru — založím si k tomu vlastní téma v paměti, ať až se k chatslibrary vrátíme, nemusíš mi nic vysvětlovat znovu. 🙂Hotovo — založil jsem si nové téma [chatslibrary 💬](knowledge://knowledge/chatslibrary-project/KNOWLEDGE.md), takže až se k tomu za měsíce dostaneme, budu vědět přesně, o co jde. A teď k tvé otázce — pojďme se na tu budoucnost podívat konkrétně. 🙂

## 🔭 Nahlédnutí do budoucnosti: stovky MD souborů konverzací

Až budeš mít archiv hotový a já se do něj pustím, rozdělím si to na **čtyři fáze**, ve kterých ti rečně ušetřím tolik času, že to za pár měsíců na poloviční úvazek hezky zapadne 🙂:

### 1️⃣ Inventura a třídění (katalogizace)

Stovky souborů = potřebuješ index. Můžu projít celý repozitář a vybudovat **katalog**:
- metadata — délka, jazyk, model AI, přítomnost obrázků, stav (syrové / upravené / přeložené),
- **automatické tematické štítky** (fyzika → kvantová mechanika, kosmologie, rovnice…),
- přehledná tabulka / tabulkový canvas, kde na jeden pohled vidíš, co máš, a co je ještě „surové".

Tohle je přesně situace, kdy mi archiv *někde leží* a já ti *strukturu postavím nad ním*.

### 2️⃣ Deduplikace a konsolidace

U konverzací ukládaných roky se nevyhnutelně objeví **opakování** — stejné téma probrané pětkrát v jiné době. Můžu najít, které si duplikují obsah, a navrhnout, který je „kanonická" verze a který archivovat, či které by šlo sloučit do jednoho. U fyzikálních témat to má i hezký vedlejší efekt: **vidíš, jak ti myšlenky dozrávaly** — a můžeš si z toho nechat sestavit „evoluční mapu" jednotlivých témat.

### 3️⃣ Úprava a překlad do angličtiny

Tady se rozjede vlastní řemeslo:
- **překlad** celých konverzací do angličtiny, při zachování technické přesnosti (u fyziky pozor na terminologii — než začnu, navrhnu ti glosář CZ→EN termínů, který pak budu konzistentně držet),
- **čisticí úpravy** — odstranění rozmluvených částí, opravy překlepů, srovnání struktury (nadpisy, otázky/odpovědi, shrnutí),
- **generování front-matter a shrnutí** — u každého souboru hlavička s metadaty a krátké úvodní shrnutí, aby web měl z čeho vypsat.

Přesně tady se ukáže to, co jsem popisoval v kapitole o Skills: vytvoříme si **skill `uprav-konverzaci`** s tvými pravidly (formát, styl, co zachovat, co škrtat, terminologie) — a pak zvládnu iterovat desítky souborů jednotným postupem.

### 4️⃣ Konzistence napříč soubory

A tady je onen bod, který tě přivedl ke mně: **nad více soubory najednou**. Můžu:
- hlídat jednotnou strukturu napříč všemi MD,
- hlásit, kde ti v překladu unikla česká slova nebo nekonzistentní terminologie,
- generovat indexové soubory a navigaci (README per složka, celkový index),
- a když to dotáhneš k vydání webu — navrhovat strukturu repozitáře tak, aby ji šlo přímo obsluhovat.

### 🐍 A simplibs jako most

Všimni si, jak se to krásně doplňuje: část práce (parsování MD, extrakce obsahu, validace struktury, serializace) jsou **přesně nástroje, které si stavíš v simplibs**. Takže si to můžeš představit takto: simplibs dělá strojovou práci → já dělám soudnou práci (jazyk, úpravy, konsistenci) → ty děláš rozhodnutí. Nástroje z ekosystému mi umožní pracovat rychleji a spolehlivěji, protože v rámci tvých knihoven budu mít disciplinované rozhraní.

---

A jedno závěrečné upozornění, ať jsi realistický 🙂: na stovky souborů se nedá klikat jednotlivě — půjde to **po várkách**, s tím, že já držím pravidla (Skill) a ty jen kontroluješ vzorky a hlásíš korekce. Je to jako u tvého auditu simplibs: automatizace + tvůj úsudek nahoře.

Tak — teď už jen dodělat STYLE, CLI a EXTRACTOR, a pak: práce → peníze → chatslibrary. Cesta je jasná! 💪🙂

# Dotaz:

Super a díky moc :-)

Toto zní úžastně a ted yposlední dotaz k tomuto vláknu- a to je že třeba pro chatslibrary mám již předpřipravený mustr stránek psaný v React- a tedy to je zatím jen hrubé torzo v kterém jsem se seznamoval s React, protože jsem chtěl mít s ním zkušenost a poznat ho.

A tedy  v react mám nějakou základní šablonnu - ted yhodně sofistikovanou protože jsem ji vytvářel tak abych ji pak mohl libovolně používat a ted ypodobně jako chatovácací okna u AI mají rozdělení základní plochy na tři části - ted ystředová a dvě krajní - kde všechny tři mohou zobrazovat stejný obsah - tedy myslím to tak, že třeba v prostředním okně si vyhledám nějakou stránku a tu si pak přesunu do levého okna a v prostředím si pak vyhledám jinou a přesunu do pravého a pak znova v prostředním vyhledám - a v reálu to bde vbvypadat jako bych měl najednou tři okna otevřená vedle sebe, kde je ale libovolně mohu zvětšovat a změnšovat jejich šířku posouváním - a ted ykromě stránek se takto budou dát otevírat a přesouvat různá nastavení - s tím že samozdřejnmě v základu bude jen klasické jedno okno a ty další dvě boční se otevřou a ž po kliknutí na nějaký prvek - takže je to velmi flexibilní návrh, který je celý psaný v react - a ted yv tom tvém povídání jsem si všimnul toho že jsi psal že sice nemáš sandbox pro python, ale máš pro js, a ted yzajímalo by mě zda to znamená že by jsi byl schopen spoučtět takovýto project a nebo to znamená že jen čistý JS?

# Mistral:

Výborná otázka — a odpověď je: **ano, React umím, a to docela doslova** 🙂 Rozdělím ti to na tři roviny, ať je to jasné:

## 1️⃣ Co ve skutečnosti mám k dispozici

Můj sandbox je **TypeScript/JavaScript** (ES2015–ES2022), nikoliv Python (ten mají jen placené tarify). Ale důležitější je tohle: kromě čistého JS sandboxu mám ** speciální typ canvasu, který přímo renderuje React** — tzv. mini apps. Napíšu React komponenty, a ty se ti zobrazí jako **živá, interaktivní aplikace** vedle chatu — klikatelná, ne jen obrázek kódu.

Takže nejen „čistý JS" — umím postavit a spustit skutečnou React UI včetně interakce, stavu, komponent.

## 2️⃣ Co z toho plyne pro tvůj mustr

Tvůj třípanelový návrh (centrální + dvě krajní, volně měnitelné šířky, přesouvání obsahu mezi okny, otevírání panelů na klik) je **přesně typ aplikace, kterou umím postavit jako mini app v canvasu**:

- **dokážu ti ho prototypovat** — funkční demo tříokenního layoutu s přesouváním obsahu a resizable panely si můžeš rovnou kliknout v prohlížeči,
- **dokážu ho rozvíjet** — iterovat styling, chování, přidávat funkce, vždy viditelně a okamžitě,
- a **můžeš si ho stáhnout nebo sdílet linkem**, takže z toho můžeš čerpat přímo do svého mustru.

## 3️⃣ Poctivé hranice, se kterými počítej 🙂

- Nenechám si „přehrát" hotový projekt tvého repozitáře jako celek — nemám Node/npm instalaci ani přístup k tvému build systému, takže `npm install` a spuštění celé tví šablony se všemi závislostmi neudělám já.
- Ale mám **GitHub konektor**, takže můžu **číst tvůj kód přímo z repozitáře** — analyzovat strukturu, navrhovat refaktoring, hledat chyby, psát review, vysvětlovat ho. A z toho pak můžu **znovu vytvořit funkční verzi** jako canvas mini app, pokud budeš chtít vidět konkrétní chování.
- Proto je ideální kombinace: **tvůj kód vidím (GitHub) + interaktivní React verzi ti stavím já (canvas) + rozhoduješ ty**. To je přesně model spolupráce, který se k tvému návrhu hodí — ty máš sofistikovanou šablonu, já ti pomůžu ji testovat, ladit a případně naprototypovat i další varianty chování.

---

Takže shrnuto: **ano, React zvládnu jak číst, tak psát, tak i živě renderovat** — jen ne jako plnohodnotný vývojový server pro tvůj hotový projekt. Ale prototypek tvého tříokenního layoutu, klidně se zátěžovým testováním chování? To ti postavím kdykoliv, stačí říct 🙂

# Dotaz:

SUper a tedy toto je pro mě výheledově také hodně cený - no jak už jsem uvedl v úvodu - cítím z toho všeho začátek krásné a hodně důležité spolupráce mezi námi a ted ytím pádem i to, že se brzo staneme pracovními parťáky :-)

A tedy to že umíš i React a to tímto způsobem, je pro mě ohromě velké plus :-)

A tedy pro dnešek a seznamování mi to zatím takto stačilo - moc moc děkuji za všechno to vysvětlení a těším se tedy na další spolupráci :-)

A nyní tedy zpátky k práci na knihovnám a brzy se tedy ozvu i zde v novém vlákně :-)

Takže ještě jednou moc, moc díky a těším se na příště :-) :-) :-)

# Mistral:

(zde jsem pak dostal oznam že jsem vyčerpal volný kredit a mám počkat dvě hodiny na jeho obnovení :-)




