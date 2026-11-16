# 📨 Handout 5 (aktualizace): stav `docs/` po vláknu „dotažení docs“

Sestaveno 14. 11. 2026 na konci vlákna, které navázalo na `HANDOUT_5_DOCS.md`. Je to **první zpráva nového vlákna** a je **samostatná**: starý `HANDOUT_5_DOCS.md` ani `HANDOVER_from_tests.md` se přikládat nemusí.
Co je ověřeno, je tak napsáno; co jsem neviděl nebo nespustil, je označeno. Kdykoli je rozpor mezi handoutem a přiloženým souborem, **vyhrává soubor**; řekni a handout se opraví.
✅ hotovo a spuštěno autorem · 🟡 návrh nebo nerozhodnuto · ❌ nezačato.

Kdyby existoval samostatný „Handout 6“ pro `src`, tento soubor se s ním nekříží; je to aktualizace Handoutu 5 pro `docs/`.

---

## 1. Jak s autorem pracovat

* **Česky, klidný navrhující tón.** Žádné příkazy ani číslované rozkazy. Autor píše rychle a s překlepy. Guide a šablony jsou anglicky.
* **Jedna věc najednou, nejvýš jedna otázka v odpovědi.** Volba = možnosti s výhodami a nevýhodami, doporučení a proč, „když neřekneš nic, použiju doporučení“.
* **Doručování.** Žádné zipy ani celé projekty, jen změněné soubory a **úplný seznam změn**. Před větší dávkou domluvit obsah a říct, co ještě chybí.
  * Změny existujících souborů jedním skriptem **`apply_<téma>_<N>.py`**: hledaný text musí sedět přesně jednou, nic se nezapíše, dokud nesedí vše, `--dry-run`, zachová LF/CRLF, **už provedené přeskočí** (druhý běh nic nezmění). Šablona je `docs/structure/templates/scripts/patch.py.tmpl`.
  * Nové nebo hodně přepsané soubory jako **číslovaná dávka** `<téma>_batch_NN.txt` se značkami `# >>> cesta`, rozdělí ji `create_files` (název dávky jako argument, `--dry-run`).
  * **Čísla se neopakují**, ani napříč vlákny. Použité skripty: `apply_cleanup_1`, `apply_templates_2`, `apply_collab_3`, `apply_conftest_4`, `apply_round6b_5`, `apply_round6a_6`, `apply_round6c_7`; dávka `collab_batch_01.txt`. **Další skript má číslo 8, další dávka číslo 02** (nebo jiné téma).
* **Skripty se píšou proti aktuálním souborům autora.** Autor mezitím mění verze a přejmenovává; skript s pevnými texty pak řekne, co nenašel (jen ho nepouštět dál a poslat výpis).
  Při zastavení pomůže jednorázová diagnostika, která ukáže nejbližší řádek a rozdíl znak po znaku.
* **Každý skript se zkouší na kopii** (`--dry-run`, ostrý běh, druhý běh) a odpověď řekne, co se ověřilo a co ne.
* **Guide je doporučení, ne zákon:** pravidlo, důvod, příklad a *kdy ne*. Čtou ho i cizí lidé.
* **Kredit.** Dlouhé vlákno zdražuje každý dotaz: malé dílky, přílohy selektivně, po větším celku nové vlákno s handoutem místo přepisu chatu.
* Úplná „úmluva“ je v `docs/collaboration/README_GUIDE_COLLABORATION.md`.

---

## 2. Co je `simplibs-guide`

Nultá knihovna (`00`): **texty guide, šablony a nástroje**. Dnes složka `docs/` a prázdná kostra `src/simplibs/guide/{cli,tools,logic}`.
Nová knihovna se dělá ve třech vláknech (kód, testy, dokumentace a upload); každé dostane jen své části guide a úvodník. Pro revizi starší knihovny se předá celý guide.

---

## 3. Stav `docs/` (55 souborů, měřeno na kopii po všech skriptech)

| Oblast | Soubory | Stav |
|---|---|---|
| `docs/code/` | 10 (`README_GUIDE_CODE.md`, 3 sekce, 6 šablon) | 🟡 hrubá podoba; kap. 13.3 a 13.5 sladěny s Workflow, jinak beze změny |
| `docs/tests/` | 9 (hub, `…_EXCEPTION_FUNCTION`, 3 sekce, 4 šablony) | ✅ **kolo 6 hotové, všech 14 úprav** |
| `docs/readme/` | 22 (2 guide, 5 šablon, 15 ukázek) | ✅ drobnosti v oddíle 6.5 |
| `docs/structure/` | 12 (`STRUCTURE`, `RELEASE`, `MANIFEST.toml`, 9 šablon včetně `scripts/`) | ✅ podle autora; STRUCTURE je viděný jen částečně (viz oddíl 9) |
| `docs/collaboration/` | 2 (`README_GUIDE_WORKFLOW.md`, `README_GUIDE_COLLABORATION.md`) | ✅ nový guide, round 1 |
| chybí | `README_GUIDE.md`, hlavní README `simplibs-guide`, úvodníky vláken, briefy pro kód a dokumentaci | ❌ |

Pilot guide testů (`simplibs-extractor-css`, 66 souborů ze samotného guide): Windows, Python 3.11.9, **763 prošlo, pokrytí 99,86 %**, `fail_under = 100` funguje.
Jediná mezera byla jedna větev v `logic/_helpers/build_outline.py`, kterou opravuje `patch_css_tests_1.py`. **Neověřeno:** zda byl patch pustěn a jak dopadl; běh GitHub Actions (`checkout@v7`, `setup-python@v6`, Python 3.14); test entry pointu.

---

## 4. Co se v tomto vlákně udělalo (vše spuštěno autorem, nic dalšího přikládat netřeba)

| Skript | Co změnil |
|---|---|
| `apply_cleanup_1` | `README_MAIN.md.template` (novější, s tokeny) nahradil `.tmpl`; `structure/tools/` → `structure/templates/scripts/`; v `MANIFEST.toml` přepsáno 10 cest |
| `apply_templates_2` | `test_public_api` a `test_architecture` mají token `@@IMPORT@@` a `TODO(simplibs)` na místech pro autora; manifest doplněn; ~50 zmínek `.template` a odkazů na `_old/templates2/` přepsáno |
| `collab_batch_01` | nový `README_GUIDE_COLLABORATION.md`; přepsané `create_files.py.tmpl` a `patch.py.tmpl` |
| `apply_collab_3` | Workflow a kap. 13.3/13.5 guide kódu říkají totéž (jeden mechanismus: dávka + `apply_*.py`); psáno pro Workflow kola 6 |
| `apply_conftest_4` | `conftest.py.tmpl` zůstává **nabídkou bloků**, má `TODO(simplibs)`, z manifestu pryč |
| `apply_round6b_5` | blok F (sdílená seedovaná data) v `conftest` i setup guide, poznámka o sandboxu ve Workflow, řádek v briefu |
| `apply_round6a_6` | hub, recepty (*Warnings*, *Offsets and spans*, nové řádky), `assert_rule_contract` |
| `apply_round6c_7` | `DOMAINS` v receptech a šabloně, skutečné příklady `assert_action` a `assert_profile` z pilotu |

---

## 5. Rozhodnuto (změny oproti Handoutu 5 tučně)

* Šablona je `<jméno cílového souboru>.tmpl`. `MANIFEST.toml` je **v `docs/structure/`** (ne v `templates/`); skripty šablon jsou v **`docs/structure/templates/scripts/`**.
* **`conftest.py.tmpl` není v manifestu:** je to nabídka bloků A až F, ne soubor, který má každá knihovna. **Legenda `status: pending` z manifestu zmizela**, nic ji nepoužívá.
* Druhy souborů: copy, tokens, fill, empty, made by itself. Tokeny `@@NAME@@`, `@@IMPORT@@`, `@@UPPER@@`, `@@YEAR@@`, `@@ABOUT@@`; `TODO(simplibs)` musí zmizet před vydáním a **nezůstává v kódu**.
* **Jeden mechanismus doručení pro kód i testy** (dávka + číslovaný apply skript s `--dry-run`); celý soubor se posílá znovu jen záměrně a odpověď to řekne.
* **Jména:** `<téma>_batch_NN.txt`, `apply_<téma>_<N>.py`; čísla se neopakují.
* Ostatní (standardy knihovny, `py.typed`, `.gitattributes`, `fail_under = 100`, Python 3.11 až 3.14, rozložení `docs/<oblast>/{templates,sections,examples}`, kód: kotva `# Annotations` atd.) platí beze změny z Handoutu 5.

**Rozhodnutí 5a až 5g z Handoutu 5:** autor je přijal „podle doporučení“. Skutečně aplikováno je jen 5b (cesty od jednoho kořene), 5c, 5d, 5e. **Zbývá:** 5a (vydání: anotovaný tag, PyPI rovnou, zprávy commitů) patří do `README_GUIDE_RELEASE`, které jsem v tomto vlákně neměnil; 5f (šest návrhů z Handoutu 3) a 5g (čísla jako snímek) patří do přepisu guide kódu. Kdykoli lze vrátit.

---

## 6. Co zbývá

**6.1 První úkol nového vlákna: kompletní kontrola celé `docs/`** (autor nahraje čerstvý zip; po mých skriptech a jeho ručních přejmenováních mohly vzniknout nové nesrovnalosti)
* **Odkazy a kotvy.** Naměřeno na kopii: ~550 odkazů, **61 hlášených jako rozbité**. Z toho 9 jsou **falešné poplachy**: kontrolní skript v kotvách odstraňoval podtržítka (`#assert_profile`), GitHub je zachovává.
  **Slug musí podtržítka ponechat.** Zbytek jsou hlavně staré složky (`code_guides/`, `tests_guides/`, `readme_guides/`, `structure_guides/`, verzované názvy `README_GUIDE_CODE_3.md#…`), hlavně v `STRUCTURE` (`MANIFEST` je už opravený). Odkazy uvnitř ukázek README se do počtu nepočítají: jsou to snímky skutečných README a odkazují do skutečných knihoven.
  Jeden skript: přepsat odkaz podle jména cíle a pak ověřit, že cíl i kotva existují (zárodek: `check_docs.py`, oddíl 8).
* **Tón.** Naměřená výchozí hodnota (*must / never / always / only*): kód 12/11/7/61, hub testů 3/2/2/14, STRUCTURE 8/11/2/33, RELEASE 4/1/0/2, Workflow 5/5/1/7, COLLABORATION 0/0/0/6.
  Formulovat „zkontroluj, jestli“ místo povinnosti, ke každému pravidlu *kdy ne*.
* **Nesrovnalosti, které jsem viděl a ještě neřešil:**
  * `README_GUIDE_STRUCTURE.md` nemá sekci o `test_architecture.py` (je popsaný jen v guide testů) a pořád obsahuje staré složky.
  * Kap. 14.2 guide kódu tvrdí, že šablony mají `<PLACEHOLDER>` a komentář nahoře; platí `TODO(simplibs)` a tokeny.
  * Guide odkazují na neexistující `README_GUIDE.md`, `README_GUIDE_PROJECT.md` a `check_links`.
  * Status Workflow říká „Moved to the structure guides“, ale soubor je v `collaboration/`; Workflow a COLLABORATION na sebe odkazují zpět navzájem (nadřazený hub neexistuje).
  * `README_GUIDE_COLLABORATION_1.md` (starší koncept) autor smazal; já jsem ho neviděl.
  * Fakta na více místech (verze Pythonu, `fail_under`, verze Actions, závislosti, názvy chyb).

**6.2 Guide kódu** (`HANDOUT_3_FINAL_GUIDE.md`, oddíl 5): změkčit tón, přepsat 2.1, 2.5, 2.6, 3.5, 4.2, 4.4, 5.1, 5.2, 6.4, 7.7, 10, upravit šablony (`Args`/`Returns`, `# Annotations`, titulek poznámek), doplnit 14.2, najít starou větu, že `_DESIGN_NOTES` zapisují změny.

**6.3 README** (výběrově z dřívějšího chatu o README): galerie `README_MODES`, lehká karta pro pravidla, README pro `protocols/` a malé `tools/`, hub README pro kotvu, sdílené části obou guide, duplicitní emoji, limit délky, vstupní `README_GUIDE.md`.

**6.4 Úvodníky, briefy a tabulka „balíčky pro vlákno“** (co přiložit při které práci); `TESTS_BRIEF` existuje, brief pro kód a dokumentaci ne. Šablona úvodní zprávy vlákna a předávacího dokumentu neexistuje.

**6.5 Testy:** pustit `patch_css_tests_1.py` (pokud ještě ne), ověřit CI, druhý pilot v čistém vlákně jen z guide, briefu a kódu (`extractor-html`, nebo `-python` pro slepé srovnání).
Poznámky z tohoto vlákna: `ORIGINS` v šabloně `test_public_api` je zobecnění (pilot má dva ruční testy); `fail_under` hláška v setup guide je pozorované znění z pilotu („Coverage failure … fail-under=100“), ne ověřené CI; v bloku F je `PIECES` záměrně prázdný.

**Mimo toto vlákno:** `src` (nástroje; námět: generátor z `MANIFEST.toml`, kontrola odkazů, a motor „najdi přesně jednou a nahraď“ ze šablony `patch.py.tmpl`), hlavní README a `README_GUIDE.md` nakonec, zkušební běh celé nové knihovny.

---

## 7. Kontrolní seznam na konec

* **Tón** (viz 6.1) a *kdy ne* u pravidel · **odkazy a kotvy** (podtržítka zachovat) · **přípony:** v textech nezbývá `.template` a `_old/`; v kopii zbýval jen STRUCTURE.
* **Zbytky:** řádky „Status: round N“ a značky ⏳/🟡 v hlavičkách, „Open questions“ s vyřešenými body, `TODO(simplibs)` v šablonách proti zákazu v kódu.
* **Rozpory mezi guidy** a **fakta na více místech** (viz 6.1) · **ukázky README** jsou snímky: sedí se současným guide? · **konce řádků:** všechny soubory v `docs/` mají LF.
* **Bezpečnost.** Starting pack měl v `__DOC__` soubory s tokenem a recovery kódy. Stav zneplatnění **nevím**; ověřit a tyto soubory nikdy nepřikládat do chatu.
* **Audit před 1.0.0** (ne guide): body z Handoutu 3, oddíly 6 a 7.

---

## 8. Staré podklady: verdikt (beze změny)

* **`README_GUIDE_PROJECT.md`** je nahrazen guide struktury a vydání; archivovat. Předtím ověřit, že nové texty obsahují: tabulku „Things that agree“, kontrolní seznam před vydáním, tabulku „Gotchas“ (`py.typed` a `package-data`, setuptools 77, `pytest>=9.0` kvůli `subtests`, cizí `dev` závislost, odznak „no status“, názvy chyb), příkazy pro ověření `py.typed` (`pip wheel . --no-deps`), `grep` pro porovnání závislostí s importy a pravidla changelogu.
* **`konvence kodu.md`** psaný v první osobě, překrývá guide kódu; věta o `_DESIGN_NOTES` odporuje pozdějšímu rozhodnutí; archivovat, nepředávat AI. Odstavec o `is_path_readable` je návrhová poznámka, ne pravidlo.
* **`check_docs.py`** je zárodek kontrol v `src`: umí odkazy a kotvy (`headings_of`, `links_of`, `github_slug`), jména chyb proti dokumentaci a veřejná jména z `__all__`. Slepá místa: čte jen `docs/README_*.md` v jedné úrovni, jeden prefix, nehlídá `TODO(simplibs)` ani `<…>`.

---

## 9. Co jsem neviděl

V tomto vlákně jsem **celé** četl jen `README_GUIDE_WORKFLOW.md` (kolo 6), `README_GUIDE_COLLABORATION.md` a pilotní soubory. Z ostatních guide jsem četl **jen místa, kterých se úpravy týkaly**, plus strojová měření celé složky (tón, odkazy, přípony).
**Neviděl jsem celé:** `README_GUIDE_CODE.md`, `README_GUIDE_STRUCTURE.md`, `README_GUIDE_RELEASE.md`, oba README guide, `HANDOUT_3_FINAL_GUIDE.md`; sekce `design_notes`, `classes`, `validation_exceptions`; obsah 15 ukázek README; README knihoven jen názvy a velikosti.
Skripty jsem zkoušel na kopii složené ze zipu z počátku vlákna a z Workflow, kterou autor poslal; **ne na jeho celé složce**. Čísla v oddíle 6.1 jsou z té kopie.
