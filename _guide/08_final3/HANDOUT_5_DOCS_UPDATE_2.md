# 📨 Handout 5 (druhá aktualizace): stav `docs/` po vláknu „finální guid“

Sestaveno 15. 11. 2026 na konci vlákna, které navázalo na `HANDOUT_5_DOCS_UPDATE.md` a `HANDOUT_3_FINAL_GUIDE.md`.
Je to **první zpráva nového vlákna** a je **samostatná**: starší handouty (`HANDOUT_5_DOCS.md`, `HANDOUT_5_DOCS_UPDATE.md`, `HANDOUT_3_FINAL_GUIDE.md`) se přikládat nemusí.
Co je ověřeno, je tak napsáno; co jsem neviděl nebo nespustil, je označeno. Kdykoli je rozpor mezi handoutem a přiloženým souborem, **vyhrává soubor**.
✅ hotovo · 🟡 návrh nebo nerozhodnuto · ❌ nezačato · 👁 viděno · ⛔ neviděno

---

## 1. Jak s autorem pracovat (beze změny, plus jedna věc)

* **Česky, klidný navrhující tón.** Žádné příkazy ani číslované rozkazy. Autor píše rychle a s překlepy. Guide a šablony jsou anglicky.
* **Jedna věc najednou, nejvýš jedna otázka v odpovědi.** Volba = možnosti s výhodami a nevýhodami, doporučení a proč, „když neřekneš nic, použiju doporučení“. Autor to obvykle potvrdí slovem „souhlas“.
* **Doručování.** Žádné zipy ani celé projekty, jen změněné soubory a **úplný seznam změn**. Před větší dávkou domluvit obsah a říct, co ještě chybí.
  * Změny existujících souborů jedním skriptem **`apply_<téma>_<N>.py`** (hledaný text musí sedět přesně jednou, nic se nezapíše, dokud nesedí vše, `--dry-run`, zachová LF/CRLF, **už provedené přeskočí**). Šablona: `docs/structure/templates/scripts/patch.py.tmpl`.
  * Nové nebo hodně přepsané soubory jako **číslovaná dávka** `<téma>_batch_NN.txt` se značkami `# >>> cesta`, rozdělí ji `create_files`.
  * **Čísla se neopakují.** Použité skripty: 1 až 20 (viz oddíl 3). Použité dávky: `collab_batch_01`, `hub_batch_02`. **Další skript má číslo 21, další dávka číslo 03.**
* **Každý skript se zkouší na kopii** (`--dry-run`, ostrý běh, druhý běh) a odpověď řekne, co se ověřilo a co ne.
* **Guide je doporučení, ne zákon:** pravidlo, důvod, příklad a *kdy ne*.
* **Kredit.** Dlouhé vlákno zdražuje každý dotaz: malé dílky, přílohy selektivně.
* **Nové:** autor mezitím **zkouší guide na nových knihovnách** (kód, testy, dokumentace) a **sbírá podněty z praxe** bokem. Přinese je do nového vlákna. Půjde hlavně o rozšíření existujícího obsahu (např. popis testovacích funkcí), ne o hlubší úpravy.
* Úplná „úmluva“: `docs/collaboration/README_GUIDE_COLLABORATION.md`.

---

## 2. Co je `simplibs-guide` a jak se z ní dělá knihovna

Nultá knihovna (`00`): **texty guide, šablony a (později) nástroje**. Dnes složka `docs/` a prázdná kostra `src/simplibs/guide/{cli,tools,logic}`.
**Nová knihovna se dělá ve třech vláknech za sebou** (potvrdil autor): **1. kód** (obsah `src/`), **2. testy**, **3. dokumentace a upload** (README, `docs/`, soubory projektu `pyproject.toml`, `LICENSE`, `.gitignore`, `.gitattributes`, `tests.yml`, CHANGELOG, kontrola všech souborů, na konci upload).
Co přiložit k jakému vláknu, říká tabulka v novém `docs/README_GUIDE.md` (oddíl „A library in three threads“). Revize starší knihovny = celý guide.

---

## 3. Co se v tomto vlákně udělalo

**Nic z toho autor zatím nespustil**: skripty jsou zkoušené jen na kopii složek z `docs.zip` (viz oddíl 8). Až je pustí, mohou se objevit rozdíly proti jeho aktuální složce; skript pak nic nezapíše a vypíše, kde se zastavil.

**Pořadí spuštění:** 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, pak **dávka `hub_batch_02.txt`** (`create_files.py hub_batch_02.txt`), pak 19, pak 20. Skript 18 patří až po 8, skript 19 po dávce, skript 20 po 19 a dávce. Každý s `--dry-run` nejdřív. Celý řetěz jsem pustil od začátku do konce na čerstvé kopii.

| Skript | Co dělá |
|---|---|
| `apply_links_8` | 40 odkazů: staré složky (`code_guides/` …), verzované názvy, špatné cesty; `check_links`/`check_docs` → jeden název `check_docs.py` bez odkazu; odkaz na `README_GUIDE_PROJECT` pryč |
| `apply_consistency_9` | status Workflow; kap. 14.2 guide kódu (který druh šablon má jaký značkovač); odstavec o `test_architecture.py` ve `STRUCTURE` |
| `apply_tone_10` | 5 vět ve `STRUCTURE` a `RELEASE` změkčeno (vč. nového *When not* u horní meze závislostí) |
| `apply_code_11` | guide kódu 2.1 (úrovně 00 až 03+), 2.5, 2.6, 2.8 (podtržítka, `_common`, nejnižší společný předek) |
| `apply_code_12` | 3.5, 3.6, 4.2, 4.4, 4.5 (poznámky popisují přítomnost, `# Annotations`, import přes složku); 3 položky z *Open questions* pryč |
| `apply_code_13` | 5.1, 5.2, 5.3, 5.6 (podpis, sekce docstringu podle Google + vlastní `Init Params`, `Validation pipeline`); 4 položky *Open questions* pryč |
| `apply_code_14` | 6.4, 6.7, 7.7, 7.8, ukázka raiseru, sekce `error_name` (`UPPER_SNAKE_CASE` obvykle, bez mezer kolem `=`); 2 položky *Open questions* pryč |
| `apply_code_15` | 3.4, 8.4, 8.5, 10 (jedna otázka pro poznámky, titulek jen se jménem), šablony kódu (titulek volitelný, volitelná kotva `# Annotations`, **oprava poškozeného řádku v `logic_function.py.tmpl`**) |
| `apply_code_16` | zbytek tónu a checklistů v guide kódu, 3 čísla ze snímku knihoven pryč |
| `apply_release_17` | rozhodnutí 5a (anotovaný tag, tvar commit zprávy), odznak „no status“ |
| `apply_tone_18` | 6 vět ve Workflow, hlavním README guide a README guide pro pomocná README |
| `hub_batch_02` | nové soubory: `docs/README_GUIDE.md`, `code/templates/CODE_BRIEF.md.tmpl`, `readme/templates/DOCS_BRIEF.md.tmpl`, `collaboration/templates/FIRST_MESSAGE.md.tmpl`, `HANDOVER.md.tmpl` |
| `apply_hub_19` | COLLABORATION odkazuje na briefy, tabulku a šablony; Workflow a COLLABORATION se vracejí na hub; tři odkazy „Back to the guide“ fungují |
| `apply_status_20` | „round N“ v hlavičkách → „in use“; dvě stará tvrzení ve `STRUCTURE` o release guide |

---

## 4. Stav `docs/` po všech skriptech (měřeno na kopii, 👁 skript, ne autorova složka)

| Oblast | Soubory | Stav |
|---|---|---|
| `docs/README_GUIDE.md` | nový hub | ✅ první verze |
| `docs/code/` | 10 + `CODE_BRIEF` | ✅ podle Handoutu 3 dotažený; zbylé *Open questions* (3) jsou pro audit |
| `docs/tests/` | 9 | ✅ beze změny (kromě hlaviček) |
| `docs/readme/` | 22 + `DOCS_BRIEF` | 🟡 viz oddíl 6 |
| `docs/structure/` | 12 | ✅ mírně změkčený, 9 *Open questions* beze změny |
| `docs/collaboration/` | 2 + 2 šablony | ✅ |

Měření po skriptech: odkazy ~615, **0 skutečně rozbitých** (zbývá 9 falešných poplachů: zástupné odkazy v šablonách a kotvy s `<IMPORT>`; kontrolní skript musí ponechat podtržítka v kotvách i text v ostrých závorkách). Všechny soubory v `docs/` jsou LF. V textech nezbývá `.template`, `_old/` ani „round N“. Tón guide kódu (*must/never/always/only*): 11/9/5/63; zbylá slova jsou fakta, popisy nebo text v ukázkách.

---

## 5. Rozhodnuto v tomto vlákně

* **`error_name`** je obvykle `UPPER_SNAKE_CASE`; důvod není počet, ale že je to **kód, ne věta** (jeden token v `LOG`, v `to_dict()`/`to_json()`, snadné hledání; banner může `_` ukázat jako mezeru). Prefix knihovny je volný. Autorovi se uvnitř „trochu pře“; **starší knihovny mají hlavně mezery** (viz `randomize`), převod patří do auditu. Čísla „201 z 225“ jsou z guide pryč.
* Klíčové argumenty ve volání **bez mezer kolem `=`**; podpis s anotací a výchozí hodnotou si mezery nechává.
* **Titulek poznámek** vyžaduje jen jméno, fráze za pomlčkou je volitelná. **Jedna otázka rozhoduje o poznámkách** pro každý druh souboru (konstanta, preset, anotace): je co vysvětlovat nad docstring?
* **`_common`** žije u nejnižšího společného předka svých uživatelů (varianta „v B“). Složka s podtržítkem: nic z ní neopouští knihovnu, složky uvnitř podtržítko nemají.
* **Úrovně:** 00 základ bez kódu a guide, 01 základní, 02 nadstavba pro účel nad 01, 03+ specializované nad 01 i 02.
* **Vydání (5a):** anotovaný tag, rovnou na PyPI, `chore: initial release of …` / `chore: bump to X.Y.Z`. `twine check` a TestPyPI se vědomě nepoužívají.
* **Konce řádků:** LF všude.
* **Stav v hlavičkách:** ✅ ustálené, 🟡 „in use“ (zkouší se na nových knihovnách).

---

## 6. Co zbývá

**6.1 Autor spustí skripty** (oddíl 3) a pošle výpis, kdyby cokoli nesedělo. Pak je dobré nahrát čerstvý `docs.zip`.

**6.2 První úkol dalšího vlákna (podle autora):** složka **`src`** (nástroje `simplibs-guide`). Námět: `check_docs.py` (odkazy a kotvy se zachováním podtržítek, jména chyb proti dokumentaci, `TODO(simplibs)` a `<…>`, status v hlavičkách, kontrola, že odkazy v hubu a tabulce vláken žijí), generátor nové knihovny z `MANIFEST.toml`, engine „najdi přesně jednou a nahraď“ z `patch.py.tmpl`. Zbylé otevřené body `STRUCTURE` (kde nástroje žijí, generátor, rok v `LICENSE`, kontrola README) tomu dají tvar.
**Pak** rozšíření o podněty z praxe a **hlavní README** `simplibs-guide`. Autor zvažuje, zda src a rozšíření/README rozdělit do dvou vláken podle objemu.

**6.3 Věci, které zůstaly otevřené z tohoto vlákna**
* 🟡 **„Cizí `dev` závislost“** a příkaz **`pip wheel . --no-deps`** (oba z oddílu 8 Handoutu 5; starý `README_GUIDE_PROJECT.md` jsem nikdy neviděl). Autor to nedokáže spojit; nejspíš se vyřeší hledáním „dev“ ve starém souboru. **Důvod `pytest>=9.0` (subtests) je v komentáři `pyproject.toml.tmpl`**, do `STRUCTURE` chybí jediná věta; dosud nepřidáno.
* 🟡 **`logic_function.py.tmpl`**: poškozený řádek `from docs` + `<package> import <Name>` jsem opravil **odhadem** na `from ..<package> import <Name>`; ověřit.
* 🟡 **Příklad úrovně 00 (`anorch`)** z Handoutu 3 jsem nerozluštil; v guide je jen `simplibs-guide`.
* 🟡 **Dvě drobnosti pro audit knihoven:** `HasRemainder.__init__` drží tři parametry na jednom řádku; `check_docs.py` dnes čeká jeden prefix chyb na knihovnu, což se s volným prefixem rozchází.
* 🟡 **Obsah guide README** (`MAIN_README`, `HELPER_READMES`): *Open questions* beze změny (délka README, galerie `README_MODES`, lehká karta pravidel, README pro `protocols/` a `tools/`, emoji knihoven, odznaky). Tón jen v šesti větách.
* 🟡 **Tón:** zbývá jen ruční výběr (*only* ve `STRUCTURE`, 33×) a případné nové věty.
* 🟡 **Briefy a šablony vláken** jsou první verze; pole (např. *Hot paths*, *The problem the library solves*) se doladí po prvním použití.
* ❌ **Hlavní README `simplibs-guide`**, úvodníky konkrétních vláken jako samostatné soubory (je jen `FIRST_MESSAGE`), druhý pilot testů (`extractor-html`, nebo `-python`), ověření CI (`checkout@v7`, `setup-python@v6`, Python 3.14), zda byl pustěn `patch_css_tests_1.py`.
* ❌ **Audit před 1.0.0 každé knihovny** (body z Handoutu 3, oddíly 6 a 7: dva soubory s `Params:`/`Return:`, historie v poznámkách `file/logic/operations`, prázdná kotva `# Outers`, mezery v `error_name` a kolem `=` v `signature`, smíšené konce řádků, 12 modulů v `actions` bez `_DESIGN_NOTES`, trasování výjimek `"simplibs/"`).
* ❌ **Bezpečnost:** starting pack měl v `__DOC__` soubory s tokenem a recovery kódy; stav zneplatnění **nevím**. Takové soubory nikdy nepřikládat do chatu.

---

## 7. Co přiložit k dalšímu vláknu

* **Tento handout.** (`HANDOUT_3_FINAL_GUIDE.md` a starší už ne: jeho oddíly 3 a 5 jsou provedené, oddíly 6 až 8 jsou v oddíle 6.3 výše.)
* **Čerstvý `docs.zip`** po spuštění skriptů (nebo jen `docs/README_GUIDE.md`, `docs/structure/MANIFEST.toml`, `docs/structure/README_GUIDE_STRUCTURE.md`, `docs/structure/templates/scripts/`, `check_docs.py` pro vlákno `src`).
* **Podněty z praxe**, které autor sbírá, až bude řeč o rozšíření.
* README knihoven (`READMES.zip`) jen pokud půjde o README.

---

## 8. Co jsem neviděl

* **Celé** jsem četl jen `README_GUIDE_RELEASE.md`, `README_GUIDE_COLLABORATION.md` a `TESTS_BRIEF.md.tmpl`. Z guide kódu jsem četl kapitoly, kterých se úpravy týkaly (2, 3.4 až 3.6, 4, 5, 6.4, 7.7 až 7.8, 8.4, 10, checklisty) a výčty. ⛔ Neviděl jsem celé: `README_GUIDE_STRUCTURE.md` (jen kap. 4.4, 4.8, 5 a dílčí místa), `README_GUIDE_TESTS.md`, oba README guide, sekce testů, 15 ukázek README, ostatní šablony; `README_GUIDE_PROJECT.md` (už není v zipu).
* Z `READMES.zip` jsem otevřel jen seznam souborů, `01-02_README_EXCEPTION.md` (tvrzení o `to_dict()`/`LOG`) a jednu řádku z `01-08_README_RANDOMIZE.md`. **Kód knihoven jsem neviděl**, takže poměr `error_name` s mezerami a podtržítky neumím říct.
* `chat.md` jsem četl jen na konci.
* **Skripty jsem zkoušel jen na kopii složek z `docs.zip`**, ne na autorově celé složce a ne pod Windows. Nezkoušel jsem, jak se nové texty zobrazí na GitHubu.

---

## 9. Kontrolní seznam na konec každého dalšího dílku

* **Odkazy a kotvy** (podtržítka zachovat, text v ostrých závorkách v nadpisu ponechat) · **tón** (*kdy ne* u pravidel) · **zbytky:** „round N“, `.template`, `_old/`, vyřešené body v *Open questions*, `TODO(simplibs)` v kódu · **konce řádků:** všechno LF · **fakta na více místech** (Python 3.11 až 3.14, `fail_under = 100`, `checkout@v7`, `setup-python@v6`, `pytest>=9.0`, `setuptools>=77.0.3`) · **bezpečnost:** žádný token v příloze.
