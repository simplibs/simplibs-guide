# 📨 Handout 4 (verze 1): struktura knihovny a `simplibs-guide`

Sestaveno 12. 11. 2026 **v průběhu** vlákna STRUKTURA PROJEKTU A NÁSTROJE. Slouží dvakrát: (1) jako první zpráva **pokračování** tohoto vlákna (kapitoly 5 až 9, guide
vydání a spolupráce, automatizace) a (2) později jako vstup finálního vlákna (sjednocení a audit). Co je zjištěno z podkladů, je tak napsáno; co jsem neviděl, je označeno
(„nevím“, „neověřeno“). ✅ hotovo a ověřeno v pískovišti · 🟡 návrh nebo nerozhodnuto · ❌ nezačato.

---

## 0. Jak tento handout použít

Vlož ho jako první zprávu nového vlákna a přilož soubory z oddílu 8. **Přepis chatu přikládat nemusíš:** vše potřebné je tady, a dlouhý přepis by vlákno zase zatížil.
Kdykoli je rozpor mezi handoutem a přiloženým souborem, **vyhrává soubor**; řekni a handout opravím.

---

## 1. Co je simplibs (stručně)

* **Mikroknihovní systém v Pythonu**, autor **Dalibor Sova (Sudip2708)**; mluvíme česky, kód a dokumentace jsou anglicky. Jmenný prostor `simplibs.*`, PyPI a GitHub `simplibs-<NAME>`,
  MIT, **Python 3.11+**, rozložení `src/simplibs/<IMPORT>/`, `src/simplibs/` je sdílený jmenný prostor bez `__init__.py`; verze `0.x` jsou Alpha.
* **Úrovně:** `00` kotva `simplibs-anchor` (bez kódu, drží doménu) a nově **`simplibs-guide`** · `01` základy (`sentinels`, `exception`, `rules`, `validate`, `types`, `actions`, `object`,
  `randomize`, `regex`, `patterns`, `markdown`) · `02` domény (`path`, `file`, `style`, `cli`, `logger`, `serialize`, `text`) · `03` `extractor` + doplňky `-python`, `-javascript` (vydané)
  a `-css`, `-html` (jen kód, bez testů a dokumentace).
* **Filosofie:** Dyslexia-friendly (malé jednotky, vysvětluje se **proč**), Programmer's Zen, Defensive Style, Minimalism, Code as Craft.
* **Pracovní prostor** autora: PyCharm na Windows, složky `LIBS/NN-NN__NAME/simplibs-<name>`; tyto číslované složky jsou mimo repozitář.

---

## 2. Vize `simplibs-guide`

Nultá knihovna s vlastním repozitářem a PyPI. Obsahuje **texty guide, šablony a nástroje** (příkazy v terminálu); zatím je to složka `docs/` a prázdná kostra
`src/simplibs/guide/{cli,tools}`. Hlavní README seznamuje a odkazuje na pomocná; pomocná jsou dělená podle oblasti a fáze práce.

* **Primární cíl je naše spolupráce:** autor nemá znovu vysvětlovat, jak pracujeme. Pro revizi starších knihoven dostanu celý guide; novou knihovnu stavíme ve třech vláknech
  (kód → testy → dokumentace a upload) a do každého dostanu jen relevantní části. Pro každé vlákno vznikne **úvodník**: krátký text, kde jsme a které části guide patří k vláknu.
* Rozhodnuto: texty, šablony i nástroje budou **v kole** (verze guide = verze standardu); knihovna je bez závislostí (výjimka z pravidla o kartách výjimek musí guide popsat).

---

## 3. Úmluva o spolupráci

1. **Já se ptám, autor předává.** Skládám mozaiku z toho, co si vyžádám; neodhaduji.
2. **Spor nebo volba = otázka + možnosti s výhodami a nevýhodami + doporučení a proč.** „Když neřekneš nic, použiju doporučení.“
3. **Změny:** vždy úplný odstavec k nalezení a pod ním nový text; pro soubory dávky a patch skripty (viz níže). Žádné doplňující dotazy navíc.
4. **Průběžné hlášení v chatu** (co vzniklo, co je ověřeno a neověřeno, co zkontrolovat, další krok); na konci vlákna souhrn k odškrtnutí.
5. **Pravidlo + proč.** Guide je směr, ne zákon. Starší soubory při tvorbě guide nehodnotím, chyby jen zapisuji do backlogu auditu.
6. **Mechanika dávek:** soubory přicházejí jako **očíslované `markdown_batch_NN.txt`** (nikdy pod stejným jménem, jinak se přepíšou) s řádky `# >>> cesta`, rozbalí je `create_files`; změny existujících souborů jako **`patch_round_N.py`**
   (jedno nalezení = jedno nahrazení, spouští se jednou). Každou dávku ověřuji simulací v pískovišti: vytvoření, patch, kontrola odkazů a kotev.
7. **Kredit:** dlouhé vlákno zdražuje každý dotaz (celý obsah se čte znovu). Proto malé dílky, přikládat selektivně a po větších celcích **nové vlákno s handoutem**, ne s přepisem chatu.
8. **Tón:** česky, vřele, uvolněně; autor píše rychle a s překlepy. Guide a šablony anglicky. Práce je i autorova vizitka: rychle, ale ne na úkor kvality.

---

## 4. Stav guide

| Část | Stav | Poznámka |
|---|---|---|
| `readmes/main_readmes` | ✅ | šablona převedena na `README_MAIN.md.template` s tokeny; guide má opravené odkazy na strukturu |
| `readmes/helper_readmes` | ✅ | 🟡 otevřené otázky ve vlastním guide |
| guide **struktury** (`docs/structure_guides/README_GUIDE_STRUCTURE.md`) | 🟡 | kapitoly 0 až 4 (4.1 až 4.10) ✅; **5 až 9 jsou prázdná záhlaví** |
| guide vydání, guide spolupráce | ❌ | osnova níže |
| guide testů a guide kódu | 🟡 | zvlášť; rozpory viz oddíl 6 |
| hlavní `README_GUIDE.md` a README `simplibs-guide` | ❌ | finální vlákno |
| nástroje | 🟡 | `create_files`, `patch`, `check_docs`, `check_links` existují; generátor je zatím jen simulace v pískovišti |

---

## 5. Vlákno STRUKTURA: výsledky a plán

**Hotovo (soubory v repozitáři guide; předáno 8 dávek `markdown_batch_01` až `_08`, patch 1 až 6 jsou v dávkách 02, 03 a 05 až 08; zda autor spustil všechny, ověř):**
* `docs/structure_guides/templates/`: `.gitignore.template` (vč. `*.zip`), `.gitattributes.template`, `LICENSE.template` (`@@YEAR@@`), `tests.yml.template`, `pyproject.toml.template`,
  `CHANGELOG.md.template`, `__init__.py.template`, **`MANIFEST.toml`** (zdroj → cíl, `kind` = copy/tokens/fill/empty, slovník tokenů).
* `docs/readme_guides/main_readmes/README_MAIN.md.template` (nahrazuje `README_MAIN.template.md`).
* **Ke smazání:** `docs/tests_guides/templates/tests.yml.template` (přesunuto) a `README_MAIN.template.md`.

**Rozhodnutí (autor):**
* **Tokeny** `@@NAME@@` (`extractor-python`), `@@IMPORT@@` (`extractor_python`), `@@UPPER@@` (`EXTRACTOR_PYTHON`, výchozí prefix chyb a názvů README, dá se přepsat), `@@YEAR@@`, `@@ABOUT@@`.
  **`TODO(simplibs)`** v konfiguraci, kódu a changelogu (u povinných hodnot jako neplatná hodnota), `<PLACEHOLDER>` v prózním README. Komentář token popisuje, ale nepíše ho celý.
* Šablona = `<jméno souboru>.template` (přípona na konci); **kopie je shodná s výsledkem, bez hlavičky.**
* `py.typed` je standard; `.gitattributes` s `* text=auto eol=lf`; `__NEW__/` zůstává jako koncept; `*.zip` do `.gitignore`.
* Dolní mez závislostí = aktuální verze v okamžiku přidání; jen dolní mez. LICENSE rok = rok prvního vydání. CHANGELOG: pevná slovní zásoba podsekcí, jedna odrážka = jeden řádek.
* `fail_under = 100` standard; kostra začíná jedním testem `test_public_api.py` (`test_architecture.py` až s kódem).
* `twine check` zůstává v guide vydání jako **označená volitelná věc, kterou autor vědomě přeskakuje** (přes 20 vydání bez ní).
* Nástroje v repozitářích nejsou (všechno se před uploadem uklízí do `__DOC__`); jejich umístění a názvy se rozhodnou u kapitoly o nástrojích (nápad: `unpack`, `zip` jako příkazy guide knihovny;
  zip má jednou přeskakovat vše z `.gitignore`).

**Zbývá v tomto vlákně (pořadí):**
1. Kapitoly **5** (Vznikne samo: tabulka `.coverage`, `dist`, `*.egg-info`, cache, `.venv`, `.git`, `.idea`; jedna věta u `.git` a `.venv`), **6** (Mimo repozitář: `__DOC__`, `__NEW__`, dávky, skripty),
   **7** (Shodné údaje na více místech: Python ve čtyřech místech, jméno, závislosti ×3, verze ×2, názvy chyb ×3, licence ×3), **8** (kontrolní seznamy), **9** (otevřené otázky).
2. **`README_GUIDE_RELEASE.md`:** z itineráře `upload instrukce.md` a `_IKENERAR_PRO_UPLOAD.md`; opravit vady (remote míří na `simplibs-types`, nadpis TestPyPI vs ostrý PyPI); Trusted Publishing jako zdokumentovaná volba.
3. **`README_GUIDE_COLLABORATION.md`:** úmluva z oddílu 3 + **přesun `README_GUIDE_WORKFLOW.md`** do `structure_guides` (patch skript pro dávky kódu a testů, najít a nahradit pro texty).
4. **Automatizace:** generátor z `MANIFEST.toml` (dotazy: jméno, popis, závislosti; `--force`, `--dry-run`; vypíše další kroky; `.venv` nevytváří, `git init` volitelně), `unpack`, `zip`, kontrola `TODO(simplibs)`.

---

## 6. Poznatky z podkladů (záznamy pro audit, ne hodnocení)

* **Kód guide 13.3 vs Workflow:** oprava celého souboru pod stejným markerem a `apply_*.py --dry-run` vs. jen patch `patch_round_N.py` bez `--dry-run`.
* **Kód guide 13.3** zakazuje `TODO` v kódu; `TODO(simplibs)` smí být jen v souborech ze šablon a do vydání musí zmizet.
* **Guide testů:** snippet `.gitignore` se liší od šablony; výňatek `pyproject` v `section_testing_setup` duplikuje šablonu; `pyproject_tests.template.toml` je duplicita; šablony `*.template.py` čekají na přejmenování
  na `*.py.template` (jedním skriptem i s opravou odkazů); `test_public_api` šablona potřebuje token `@@IMPORT@@`.
* **Starší knihovny:** `text` bez `Typing :: Typed`; klasifikátor 3.14 chybí (matice ho má); `tests.yml` se `@v4/@v5` a třemi Pythony, bez `fail_under`; CRLF v `.gitignore` a `LICENSE`.
* **CHANGELOG:** `cli` má zapomenutý komentář `<!-- EVERY name … -->`, `logger` zdvojený řádek `OUTPUT_FORMATS` a prázdnou odrážku, `file` starou slovní zásobu a zalomené řádky.
* **`create_files`:** prázdný obsah zapíše jeden `\n` (pro prázdný `py.typed` se hodí úprava); chybí `--dry-run`; název dávky je pevná konstanta `BATCH_FILE`, hodil by se argument příkazové řádky
  (dávky se číslují, viz oddíl 3). Do guide Workflow patří pravidlo „dávky se číslují a nikdy se nepředávají pod stejným jménem“.
* **Guide hlavního README:** bod o koncích řádků v „Open questions“ je rozhodnutý (LF); pravidlo „About blok se vkládá ručně“ vs generátor; kontrola nedoplněného README musí hledat `<…>` a `<!--`.
* **Starting pack** je zastaralá kopie `exception`; v jeho `__DOC__` jsou soubory pojmenované jako token a recovery kódy. Neotevřel jsem je; doporučil jsem je zneplatnit a vygenerovat znovu (stav nevím).
* **Uspořádání repozitáře guide** je dnes po vláknech (`code_guides`, `readme_guides`, `tests_guides`); finální vlákno ho sjednotí.

---

## 7. Finální vlákno (backlog)

1. Sjednocení a audit guide (překryvy, rozpory, styl) a vstupní `README_GUIDE.md` + hlavní README `simplibs-guide` s balíčky „co předat AI při které práci“.
2. Úvodníky vláken (kód, testy, dokumentace a upload); kapitola Spolupráce hotová.
3. Přejmenování zbylých šablon na `.template`; odstranění duplicit (oddíl 6); `.gitignore` jako odkaz na šablonu.
4. Nástroje: `check_docs` a `check_links` (slepá místa), `check_project` (pyproject × CHANGELOG × README × kód), kontrola příkladů a README.
5. Zkušební běhy: testy a dokumentace pro `extractor-css` a `extractor-html`, celá nová knihovna ze zadání.
6. Povýšení na 1.0.0 a audity starších knihoven proti guide; samostatná vlákna po dokončení guide.

---

## 8. Co přiložit do pokračování tohoto vlákna

* **Složka `docs/structure_guides/`** (guide + `templates/` včetně `MANIFEST.toml`) a `README_MAIN.md.template`, jako zip.
* `README_GUIDE_WORKFLOW.md`, `create_files.template.py`, `patch.template.py`.
* K vydání: `upload instrukce.md`, `_IKENERAR_PRO_UPLOAD.md` (případně další poznámky o uploadu z `__DOC__`; **ne soubory s tokeny nebo kódy**).
* K automatizaci: strom `src/simplibs/guide/` a skript `_create_code_zip.py`.
* Ne přikládat: přepisy chatů, kód knihoven, ostatní guide (dostanu je až ve finálním vlákně).
