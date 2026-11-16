# 📨 Handout 4: finální vlákno — sjednocení guide a vznik `simplibs-guide`

Sestaveno 11. 11. 2026 **uprostřed** vlákna STRUKTURA PROJEKTU A NÁSTROJE. Je to **verze 0**: na konci toho vlákna ji aktualizuju
(oddíl 5 a 6 dostanou rozhodnutí, oddíl 7 odškrtnuté kroky). Vlož ji jako první zprávu nového vlákna a přilož soubory z oddílu 8.
Co je v ní, je zjištěno z podkladů; co jsem neviděl, je označeno („nevím“, „neviděl jsem“). 🟡 = návrh nebo nerozhodnuto.

---

## 0. Jak tento handout používat

Dává mi stejný start, jako kdybych byl ve všech předchozích vláknech. Nic z nich neznám, dokud to nepřiložíš. Kdykoli je v textu rozpor
mezi handoutem a přiloženým guide nebo kódem, **vyhrává přiložený soubor**; řekni mi a handout opravím.

---

## 1. Co je simplibs (stručně)

* **Mikroknihovní systém v Pythonu**, autor **Dalibor Sova (Sudip2708)**. Mluvíme česky, kód a dokumentace jsou anglicky.
* Jmenný prostor `simplibs.*`; PyPI `simplibs-<n>`; GitHub `github.com/simplibs/simplibs-<n>`; MIT; **Python 3.11+**; rozložení `src/simplibs/<n>/`,
  v `src/simplibs/` **není** `__init__.py`; verze `0.x` jsou *Alpha*.
* **Úrovně knihoven:** `00` kotva (`simplibs-anchor`, složka `LIBS/00-01__ANCHOR`; bez kódu, drží doménu a README) ·
  `01` základy: `sentinels`, `exception`, `rules`, `validate`, `types`, `actions`, `object`, `randomize`, `regex`, `patterns`, `markdown` ·
  `02` doménová rozšíření (nesou vlastní akce, pravidla a anotace): `path`, `file`, `style`, `cli`, `logger`, `serialize`, `text` ·
  `03` čistý konzument: `extractor` + doplňky `-python`, `-javascript` (vydané) a **`-css`, `-html` (zatím jen kód, bez testů a dokumentace)**.
* **Filosofie** (pět bodů): *Dyslexia-friendly* (malé jednotky, jména podle práce, vysvětluje se **proč**, tabulky jako vizuální kotvy),
  *Programmer's Zen*, *Defensive Style*, *Minimalism*, *Code as Craft*.
* **Společné rysy kódu:** každá chyba je strukturovaná karta (`simplibs-exception`); `@validate_call` na vnější hranici, uvnitř se datům věří;
  1 soubor = 1 hlavní logika; každý soubor končí `_DESIGN_NOTES`; číslované kroky `# 1.`; importy s kotvami `# Outers` / `# Inners` / `# Annotations`;
  testy zrcadlí strukturu kódu; pomocná README zrcadlí domény kódu.
* **Čtyři odznaky v hlavním README** (PyPI, Python, Licence, tests) jsou pevný standard.

---

## 2. Vize: knihovna `simplibs-guide` (nové, 11. 11. 2026) 🟡 detaily

Autor založí **nultou knihovnu `simplibs-guide`** (vedle kotvy; předpokládám toto jméno a import `simplibs.guide`, potvrdit).

* **Proč samostatná knihovna:** vlastní repozitář, PyPI a `pip install`, takže se k textům mohou přidat **nástroje a terminálové příkazy**
  (založení nové knihovny, kontroly, rozbalení předaného kódu). Guide, který dnes tvoříme, je jen její začátek.
* **Hlavní README** jen seznamuje a ve správném pořadí odkazuje na pomocná README; **pomocná README** jsou rozdělená podle oblasti a podle fáze práce.
* **Dvojí role:** (1) pro **mě a autora**: nevysvětlovat pokaždé od nuly; (2) pro případné další zájemce (zatím spíš teoretické).
  **Primární cíl je naše spolupráce**; to je hlavní hodnota a motivace.
* **Dávkování podle práce:** pro revizi starších knihoven dostanu celý guide; novou knihovnu stavíme **ve třech vláknech** (kód → testy → dokumentace a upload)
  a do každého dostanu jen relevantní části guide, aby kredit nevyčerpával dlouhý kontext.
* **Úvodník vlákna:** krátký text, který autor vloží na začátek vlákna kód / testy / dokumentace. Říká, kde ve třech fázích stojíme a které
  části guide k němu patří; autor pak jen popíše aktuální úkol a pracujeme.
* Z toho plyne rozhodnutí z dřívější diskuse: **nástroje žijí v knihovně, ne ve složce** ✅. Zbývá, co přesně je v kole a na kterých závislostech stojí (oddíl 5, otázky 1 a 2).

---

## 3. Úmluva o spolupráci (z autorových slov; má se stát kapitolou guide)

Autor to popsal tak, že už se nechce opakovat. Takhle nám to funguje:

1. **Já se ptám, autor předává.** Skládám si mozaiku z toho, co si vyžádám; neposílá se všechno najednou. Nedomýšlím za něj a nepoužívám průměr
   všech podkladů: ptám se, kde si nejsem jistý, a z podkladů beru to dobré, ne průměr.
2. **Spor nebo volba = otázka + možnosti s výhodami a nevýhodami + moje doporučení a proč.** „Když neřekneš nic, použiju doporučení.“ Nic není finální, dokud to autor neřekne.
3. **Změny v kódu a textech:** vždy úplný odstavec, který se **najde**, a pod ním nový text, který ho **nahradí**; ne popis větou. Autor jen použije Najít a nahradit.
   Žádné doplňující dotazy navíc.
4. **Všechny změny a podněty se hlásí v chatu** (ne jen v souborech): autor z nich čerpá a na konci vlákna si nechá udělat souhrn k odškrtnutí. Já pak nemusím procházet vše, co jsem vytvořil.
5. **Pravidlo + proč.** Guide nemá být jen „takto to má být“, ale i vysvětlení uvažování. Dyslektický mozek si vysvětlenou věc pamatuje.
6. **Guide je inspirace se strukturou, ne zákon.** Konečné rozhodnutí je na programátorovi; psát jako „takhle to dělám a proč“, ne „musíš“.
7. **Inspirace, ne hodnocení.** Při tvorbě guide neposuzuji staré soubory; chyby si jen zapíšu do backlogu auditu.
8. **Malé dílky při únavě.** Brainstorming a posudek dřív než psaní. Kredit: soubory se posílají selektivně, práce se dělí do vláken.
9. **Co jsem četl celé a co jen strukturálně, říkám otevřeně.** Čísla a tvrzení se ověřují skriptem.
10. **Tón:** česky, vřele, uvolněně (`:-)`); autor píše rychle a s překlepy. Guide a šablony anglicky.
11. **Tlak času:** práce je i autorova vizitka, takže rychle, ale ne na úkor kvality. Druhé kolo kontroly všech knihoven přijde samostatně.

---

## 4. Stav guide k 11. 11. 2026

| Část | Stav | Poznámka |
|---|---|---|
| `readmes/main_readmes/` | ✅ | guide, šablona, About blok, 4 příklady, audit; autor spokojen |
| `readmes/helper_readmes/` | ✅ | guide, 2 šablony, `CARD_VARIANTS`, 11 příkladů; 🟡 otevřené: pojmenovaná varianta „rozšiřující README“, galerie (`README_MODES`), lehká karta pro pravidla, README pro `protocols/` a malé `tools/`, kontrola helper README |
| `README_GUIDE_PROJECT.md` | 🟡 | původně ze `style`; **v tom vlákně se přepisuje** podle oddílu 5 |
| guide testů | 🟡 | vlákno běží zvlášť, výstup jsem neviděl; dřívější guide měl sedm nezapracovaných úprav |
| guide kódu | 🟡 | v přepisu je schválená osnova `README_GUIDE_CODE` (kapitoly 0–14, sekce, šablony, pořadí psaní); samotné psaní v přepisu není, stav nevím |
| `README_GUIDE.md` (vstup) a hub README | ❌ | patří do `simplibs-guide` |
| nástroje | 🟡 | `check_docs.py`, `check_links.py`, rozbalovač `# >>> cesta`, `_create_code_zip.py`; ostatní jen nápady (oddíl 7) |

---

## 5. Vlákno STRUKTURA PROJEKTU A NÁSTROJE: co je rozhodnuto a co ne

**Rozhodnuto (autor):**
* Čtyři kategorie souborů, každá se řeší zvlášť ✅:
  1. **Doslovná kopie** (`.gitignore`, `LICENSE`, kostra `tests.yml`, legenda `CHANGELOG`): popsat co, jak a proč; nic víc.
  2. **Šablona s doplněním** (`pyproject.toml`, hlavička `CHANGELOG`, zápatí `README.md`, `__init__.py`): hlavní práce vlákna; šablona s komentáři „co sem dopsat“.
  3. **Vznikne samo** (`.coverage`, `dist`, `*.egg-info`, `.venv`, `.git`): tabulka „kdo to vytváří, proč je to ignorované“.
  4. **Autorovy pracovní věci** (`__DOC__`, dávkový soubor, `script.py`, opravné skripty) spolu se stylem práce.
* **Nedoplněná místa značit `TODO` komentářem**, aby bylo vidět, že před uploadem je vše hotové ✅ (přesná forma 🟡, otázka 6).
* **Pořadí:** nejdřív popsat soubory a udělat šablony, **automatizace až na konec** vlákna ✅.
* Každá kapitola: pravidlo → proč → ukázka → kdy neplatí; styl jako u main a helper README ✅.

**Navrženo, autor zatím nepotvrdil 🟡:** `py.typed` jako standard pro všechny knihovny (plné anotace, `Typing :: Typed`, `package-data`; výjimka jen při neúplných anotacích) ·
`.git` a `.venv` v tabulce jednou větou, generátor je nevytváří (`git init` volitelný přepínač) · LF všude + `.gitattributes` s `* text=auto eol=lf` ·
zástupné značky `@@LIB@@` místo `{{…}}` (kvůli `${{ matrix.os }}` v `tests.yml`) · z jednoho jména se odvodí PyPI jméno, import, repo i `--cov=` ·
ochrana proti přepsání (`--force`, `--dry-run`) · minimální test v kostře (prázdné `tests/` skončí kódem 5).

**Čeká na odpověď (otázky 1–8, v každé je moje doporučení):**

| # | Otázka | Doporučení |
|---|---|---|
| 1 | Co je v kole `simplibs-guide`: jen nástroje a šablony, nebo i texty guide? | texty, šablony i nástroje; verze guide = verze standardu |
| 2 | Závislosti: žádné, nebo `simplibs-*`? | žádné (vrstvy se dívají jen doleva) |
| 3 | `LICENSE`: rok pevný, nebo rok prvního vydání knihovny? | rok prvního vydání, doplní generátor |
| 4 | Dolní meze závislostí: podle čeho? | aktuální verze v okamžiku přidání; zvyšuje se, až kód potřebuje novinku |
| 5 | `CHANGELOG`: pevná slovní zásoba podsekcí? | ano: *Exceptions, Typing, Documentation, Tests & CI, Dependencies* + domény; jeden řádek = jedna odrážka |
| 6 | Forma `TODO`: jen komentář, nebo i neplatná hodnota? | značka `TODO(simplibs)` na začátku hodnoty nebo komentáře, kontrola `grep` před vydáním |
| 7 | Proces vydání: ruční `twine`, nebo Trusted Publishing? | ruční do 1.0.0 (vylepšený, s `twine check` a testem v čistém venv), Trusted Publishing jako zdokumentovaná volba |
| 8 | Skripty v repozitářích: kopie v každém, nebo příkazy z knihovny? | příkazy (`unpack`, `zip`), v repozitáři jen ignorovaný dávkový soubor |

**Automatizace (pro konec vlákna):** generátor je stejný rozbalovač jako dnešní `create_files`, jen s kostrou jako vstupem; formát `# >>> cesta` je společný.
Příkaz by se ptal na jméno, popis a závislosti, zbytek by nechal jako `TODO`. Na konci by vypsal další kroky (venv, `pip install -e .[dev]`,
první commit, repozitář na GitHubu, zapnutí Actions).

---

## 6. Co jsem zjistil z podkladů (jen záznamy, ne audit)

* **`.gitignore`:** ignoruje `.venv/ venv/`, `__DOC__/`, **`__NEW__/` (účel neznám)**, cache, `dist/ build/ *.egg-info/`, `.idea/`, `.pytest_cache/`, `.coverage`, `htmlcov/`, OS soubory, `.env`.
  Neignoruje `*.zip`, dávkový soubor ani `script.py`. Soubor má CRLF a nekončí novým řádkem.
* **`LICENSE`:** MIT, `Copyright (c) 2025 Dalibor Sova (Sudip2708)`, CRLF. Rok tedy není nutně pevná část.
* **`pyproject` (cli, extractor, text):** shodné jsou `build-system` (`setuptools>=77.0.3`), `requires-python`, `authors`, vzor `urls`, extra `dev` (`pytest>=9.0`, `pytest-cov>=5.0`),
  pytest, coverage, `packages.find`, `package-data` s `py.typed`. Mění se `name`, `version`, `description`, `keywords` (téma + `simplibs`, `simplibs-<n>`, `developer-tools`),
  `classifiers` (`Environment :: Console` jen u extractoru; `Topic`), `dependencies` (každá s dolní mezí a komentářem), `source=` a `[project.scripts]` (jen extractor).
  V `text` chybí klasifikátor `Typing :: Typed`.
* **`CHANGELOG` (cli, logger, file):** `cli` a `logger` mají shodnou kostru (*Typing, Documentation, Tests & CI, Dependencies, Exceptions* s řádkem `Error names:`), `file` je starší
  (*Package Layout, Quality Assurance*, bez *Typing* a *Exceptions*) a zalamuje řádky. V `cli` zůstal vodicí komentář `<!-- EVERY name from the code … -->`,
  v `logger` je zdvojený řádek `OUTPUT_FORMATS` a prázdná odrážka. To je přesně typ věcí, které by měla chytat kontrola a `TODO` značky.
* **`tests.yml`:** jediná proměnná část je `--cov=simplibs.<n>`; verze akcí `checkout@v4`, `setup-python@v5` (**neověřeno, jestli jsou aktuální**).
* **`upload_instrukce.md`:** itinerář prvního vydání `simplibs-validate` 0.1.0 (repozitář, `git init`, tag, GitHub Release s textem z CHANGELOGu, build, `twine upload`, ověření).
  Vady: `git remote add` míří na `simplibs-types.git`, nadpis říká TestPyPI, ale příkaz jde na ostré PyPI, chybí `twine check` a test instalace v čistém venv. Je to zdroj kapitoly o vydání.
* **Dávkový formát a `create_files`:** cesty jsou relativní ke skriptu, absolutní a `..` jsou zakázané, existující soubory se přepisují bez ptaní, okolní prázdné řádky se ořežou
  a vždy se zapíše jeden koncový `\n` (prázdný soubor, např. `py.typed`, by dostal řádek navíc; ověřit, jestli to vadí).
* **`_create_code_zip.py`:** zabalí složku, v níž leží, do `<složka>.zip` uvnitř ní. Kopie leží v `src/simplibs/<n>/` i v `tests/`, `*.zip` není v `.gitignore`
  a `.py` uvnitř balíčku se pravděpodobně dostane do kola (ověřit `python -m zipfile -l dist/*.whl`).
* **Strom `extractor`:** v kořeni je navíc `__DOC__`, `.venv`, `dist`, `.coverage`, dávkový soubor, `script.py`, opravný skript; balíček má `__main__.py`, `py.typed`, `cli/`, `plugins/`,
  `registry/`, `scripts/`, `testing/`; testy mají navíc `integration/`, `test_architecture.py`, `test_public_api.py`, `conftest.py`. Které z nich jsou v každé knihovně, nevím.
* **Kotva:** `LIBS/00-01__ANCHOR/simplibs-anchor/_guide/05_structure/` obsahuje očíslované kapitoly; obsah `_guide` a číslování ostatních kapitol neznám.

---

## 7. Co bude ve finálním vlákně (backlog; co se nestihne ve vláknu STRUKTURA, přechází sem)

1. **Sjednocení a audit guide** mezi vlákny (README main, README helper, testy, kód, projekt): překryvy, rozpory, styl; sdílené části (styl textu, odkazy, konce řádků) do jednoho vstupního souboru.
2. **`README_GUIDE.md` a hlavní README `simplibs-guide`:** seznam guide, pravidlo o autoritě (guide > příklady), *co předat AI při jaké práci* (balíčky pro kód, testy, dokumentaci a upload), odkazy na šablony a nástroje.
3. **Úvodníky vláken** (kód, testy, dokumentace a upload) a kapitola **Spolupráce** z oddílu 3.
4. **Zbytek věcí z vlákna STRUKTURA:** šablony všech čtyř kategorií, kapitola o vydání, rozhodnutí z oddílu 5, případně generátor.
5. **Nástroje:** `check_docs`/`check_links` (slepá místa: podsložky `docs/`, http odkazy, jedna `--prefix`), `check_project` (pyproject × CHANGELOG × kód: verze, závislosti, jména),
   `check_code` (přes `ast`), kontrola `TODO(simplibs)`, `unpack`, `zip`, `new` (generátor); kontrola příkladů v README a testy README.
6. **Zkušební běhy podle guide:** testy pro `extractor-css` a `extractor-html`, jejich dokumentace, a celá nová knihovna ze zadání (zatím bez kódu).
7. **Povýšení na 1.0.0:** proces kontroly vůči všem guide; zpráva, co nesedí.
8. **Audit starších knihoven** proti guide (README, kód, testy, projekt) jako samostatná vlákna; až po dokončení guide.
9. **Drobné otevřené věci:** duplicitní emoji (`⚖️`, `🧬`), limit délky README, verze GitHub Actions, `.gitattributes`, `.gitignore` jako standard, `__NEW__`, sedm úprav guide testů, otevřené otázky helper guide (oddíl 4).

---

## 8. Co přiložit

* Všechna **guide README ze všech vláken**: main, helper, testy, kód, projekt, včetně šablon a příkladů (nebo jen relevantní, podle toho, co se dělá).
* **Přepisy chatů** vláken (testy, kód, struktura); z nich se dozvím důvody rozhodnutí.
* Výstupy vlákna STRUKTURA: nový `README_GUIDE_PROJECT.md`, šablony, dávkový formát a nástroje.
* **Strom složky `_guide` v kotvě** a případné další soubory kotvy.
* Zatím nepřikládat kód knihoven; až při zkušebních bězích (`extractor-css`, `extractor-html`).
