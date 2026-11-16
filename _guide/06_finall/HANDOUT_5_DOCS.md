# 📨 Handout 5: dotažení `docs/` knihovny `simplibs-guide`

Sestaveno 13. 11. 2026 na konci vlákna „podklady a struktura“. Je to **první zpráva nového vlákna**, které dotáhne obsah `docs/`.
Co je zjištěno z podkladů, je tak napsáno; co jsem neviděl, je označeno („neviděl jsem“, „neověřeno“).
Kdykoli je rozpor mezi handoutem a přiloženým souborem, **vyhrává soubor**; řekni a handout se opraví.
✅ hotovo (podle autora) · 🟡 návrh nebo nerozhodnuto · ❌ nezačato.

Tento handout nahrazuje Handout 4 (verze 0 z 11. 11. i verze 1 z 12. 11.). **Handout 3** (guide kódu) se přikládá dál: jeho oddíly 3 až 5 jsou seznam úprav
guide kódu, oddíly 6 a 7 patří do auditu knihoven, ne do guide.

---

## 1. Jak s autorem pracovat

* **Česky, klidný navrhující tón.** Žádné příkazy ani číslované rozkazy, imperativ je autorovi nepříjemný. Píše rychle a s překlepy. Guide a šablony jsou anglicky.
* **Jedna věc najednou.** Dokončit otevřené, než se otevře další. Nejvýš jedna otázka v odpovědi.
* **Dávky.** Před každou dávkou domluvit obsah a říct, zda od autora ještě něco potřebuješ.
* **Spor nebo volba** = otázka, možnosti s výhodami a nevýhodami, doporučení a proč. „Když neřekneš nic, použiju doporučení.“
* **Doručování.** Žádné zipy ani celé projekty, jen změněné soubory a **úplný seznam všech změn**.
  Texty a drobné úpravy jedním skriptem `apply_*.py` (hledaný text musí sedět právě jednou, nic se nezapíše, dokud nesedí vše, `--dry-run`, zachovat CRLF/LF, už provedené přeskočit).
  Nové nebo hodně přepsané soubory jako **očíslovaná dávka** `# >>> cesta` (`structure_batch_NN.txt`). **Nikdy dvě dávky pod stejným jménem:** stalo se, že se přepsaly
  a pět dávek z vlákna o struktuře se muselo rekonstruovat.
* **Guide je doporučení, ne zákon.** Pravidlo, důvod, příklad a *kdy ne*. Nikde „jen takto a nikdy jinak“. Čtou ho i cizí lidé.
* **Starší soubory a knihovny se při psaní guide nehodnotí.** Chyby se zapisují do backlogu auditu před 1.0.0.
* **Kredit.** Dlouhé vlákno zdražuje každý dotaz. Malé dílky, přílohy selektivně, po větším celku nové vlákno s handoutem místo přepisu chatu.

---

## 2. Co je `simplibs-guide`

Nultá knihovna (úroveň `00`) s vlastním repozitářem a PyPI: **texty guide, šablony a nástroje**. Dnes je to složka `docs/` a prázdná kostra `src/simplibs/guide/{cli,tools,logic}`.
Hlavní README seznamuje a odkazuje na pomocná. Primární cíl: autor nemá znovu vysvětlovat, jak se pracuje; pro novou knihovnu se postupuje ve třech vláknech
(kód, testy, dokumentace a upload) a každé dostane jen své části guide a **úvodník**. Pro revizi starší knihovny se předá celý guide.
Práce se dělá ve dvou posledních vláknech: **docs** (tento handout) a **src** (Handout 6). Hlavní README a `README_GUIDE.md` jsou poslední tečka.

---

## 3. Stav `docs/` (55 souborů)

| Oblast | Co v ní je | Stav |
|---|---|---|
| `docs/code/` | `README_GUIDE_CODE.md` (kapitoly 0 až 14), 3 sekce (`classes`, `design_notes`, `validation_exceptions`), 6 šablon `*.py.tmpl` | 🟡 hrubá podoba, viz oddíl 6.2 |
| `docs/tests/` | hub `README_GUIDE_TESTS.md`, `README_GUIDE_TESTS_EXCEPTION_FUNCTION.md`, 3 sekce (`tools`, `recipes`, `setup`), 4 šablony | ✅ po pěti kolech, 🟡 kolo 6 (oddíl 6.1) |
| `docs/readme/` | `README_GUIDE_MAIN_README.md`, `README_GUIDE_HELPER_READMES.md`, 6 šablon, 15 ukázek (`examples/main_readmes`, `examples/helper_readmes`) | ✅, drobnosti v oddíle 6.5 |
| `docs/structure/` | `README_GUIDE_STRUCTURE.md` (kapitoly 0 až 9), `README_GUIDE_RELEASE.md`, 8 šablon a `MANIFEST`, 2 šablony skriptů v `tools/` | ✅ podle autora; **neviděl jsem** finální STRUCTURE, RELEASE ani přejmenované šablony |
| `docs/collaboration/` | jen `README_GUIDE_WORKFLOW.md` | 🟡 `README_GUIDE_COLLABORATION.md` chybí |
| chybí úplně | `README_GUIDE.md`, hlavní README `simplibs-guide`, úvodníky vláken, briefy pro kód a dokumentaci | ❌ |

Pilot guide testů: knihovna `simplibs-extractor-css` (66 souborů z guide, briefu a kódu). Windows, Python 3.11.9: **763 prošlo, 0 selhalo, pokrytí 99,86 %**, `fail_under = 100` funguje.
Jediná mezera je jedna větev v `logic/_helpers/build_outline.py` (41→43); opravuje ji `patch_css_tests_1.py`. GitHub Actions běh ani test entry pointu zatím **neověřeno**.

---

## 4. Rozhodnuto

**Rozložení a pojmenování**
* `docs/<oblast>/{templates, sections, examples}`; oblasti `code`, `readme`, `tests`, `structure`, `collaboration`. Ukázky zrcadlí šablony (`main_readmes`, `helper_readmes`, obojí množné číslo).
* Šablona je `<jméno cílového souboru>.tmpl` (`class.py.tmpl`, `tests.yml.tmpl`). **Změna oproti vláknu o struktuře, které psalo `.template`.**
* `ABOUT_SIMPLIBS.md.tmpl` má příponu `.tmpl` (vkládá se do README beze změny).
* `README_GUIDE_WORKFLOW.md` je v `docs/collaboration/` (vlákno o struktuře počítalo se `structure_guides/`).
* Práce se dělá po vláknech: kód (s poznámkami k návrhu), testy, dokumentace.

**Šablony a tokeny**
* Druhy souborů: **copy** (shodné s výsledkem, bez hlavičky), **tokens**, **fill**, **empty**, **made by itself**.
* Tokeny `@@NAME@@`, `@@IMPORT@@`, `@@UPPER@@`, `@@YEAR@@`, `@@ABOUT@@`; komentář token popisuje, ale nepíše ho celý.
* `TODO(simplibs)` v konfiguraci, changelogu a souborech ze šablon (u povinných hodnot jako neplatná hodnota); `<PLACEHOLDER>` v prózním README. Musí zmizet před vydáním a **nezůstává v kódu**.
* `MANIFEST` mapuje zdroj na cíl a druh; `status = "pending"` u šablon, které čekají na úpravu.

**Standardy knihovny**
* `py.typed` s `package-data`; `.gitattributes` s `* text=auto eol=lf`; `*.zip` v `.gitignore`; `__DOC__/` jako autorův šuplík mimo repozitář, `__NEW__/` jen jako koncept.
* `fail_under = 100`; kostra začíná jedním testem `test_public_api.py`, `test_architecture.py` až s kódem.
* Dolní mez závislostí = verze aktuální při přidání, jen dolní mez. Rok v `LICENSE` = rok prvního vydání. CHANGELOG má pevnou slovní zásobu podsekcí, jedna odrážka = jeden řádek.
* Python 3.11 až 3.14 v matici CI; `checkout@v7`, `setup-python@v6` (stav červenec 2026, před vydáním ověřit).
* `twine check` je v guide vydání označený jako volitelný krok, který autor vědomě přeskakuje (přes 20 vydání bez něj).

**Kód (Handout 3, oddíl 3):** kotva `# Annotations`; import přes složku, co složka vyváží; pravidla podtržítek a `_common` u nejnižšího společného předka; historie v poznámkách je chyba;
úrovně knihoven 00 až 03+; sekce docstringu `Args`, `Returns`, `Raises`, `Yields`; každý parametr na vlastním řádku jako ideál; prefix v `error_name` volný;
nesrovnalosti v kódu řeší audit před 1.0.0.

---

## 5. Čeká na rozhodnutí autora (s doporučením)

| # | Téma | Doporučení |
|---|---|---|
| a | **Vydání:** tag anotovaný (`git tag -a`), nebo prostý? Opravdu rovnou na ostré PyPI? Zprávy commitů (`chore: initial release of …`)? | anotovaný tag; PyPI rovnou, TestPyPI jako volitelná zkouška; zprávy nechat v otevřených bodech |
| b | **Kde žijí šablony a texty:** vlákno o struktuře rozhodlo „v kole“ (verze guide = verze standardu), autor teď připouští přesun do `src/`. Dnes jsou mimo balíček. | rozhodnout na začátku vlákna pro `src` (Handout 6, oddíl 3); do té doby držet všechny cesty v `MANIFEST` od jednoho kořene |
| c | `docs/structure/tools/` drží šablony skriptů, název se bije se `src/simplibs/guide/tools` | `docs/structure/templates/scripts/` |
| d | `MANIFEST.tmpl` není šablona, ale datový soubor; guide na něj odkazuje jako na `MANIFEST.toml` | přejmenovat zpět na `MANIFEST.toml` |
| e | `README_MAIN.md.template` vedle `README_MAIN.md.tmpl` | nejspíš novější (s tokeny) je `.template`; porovnat, nechat jeden pod názvem `.md.tmpl` |
| f | Šest návrhů z Handoutu 3, oddíl 4: `error_name` v `UPPER_SNAKE_CASE` (autor se klonil k mezerám), mezery kolem `=`, titulek poznámek, presety, `_common` „B“ místo „D“; konce řádků LF jsou rozhodnuté přes `.gitattributes` | potvrdit; `UPPER_SNAKE` je v 201 z 225 použití |
| g | Čísla v guide kódu (470 souborů, 201 z 225) a ukázkové soubory místo indexu v 14.3 | čísla označit jako snímek, ukázky nechat jako index |

---

## 6. Práce, která zbývá (návrh pořadí)

**6.1 Guide testů, kolo 6** (podle `HANDOVER_from_tests.md`, 14 úprav, aplikovat proti **aktuálním** souborům)
Hub: C4 pro `@validate_call` (jen třída `ValidationError`), nové řádky tabulky (pravidlo složené operátory, kód s varováním, registrace do cizích registrů), stav pilotu, otevřená otázka o soukromém modulu cizí knihovny.
Recepty: Warnings, Offsets and spans (tvrdit řez textu, ne ručně počítaná čísla), řádky pro operátorová pravidla, varování a `register_all`, sdílená data jako session fixture, `DOMAINS` v testu veřejného API.
Katalog: `assert_rule_contract`, `assert_action` (`deep_check=False`, `invalid_init_params`), `assert_profile` s opravdovým příkladem. Setup: `fail_under` potvrzeno, blok F v conftestu. Workflow: pískoviště s náhražkami závislostí a tracem.
Šablony: `DOMAINS` v `test_public_api`, řádek v briefu. Potom: spustit `patch_css_tests_1.py`, CI, druhý pilot (`extractor-html` nebo `-python`) v čistém vlákně.

**6.2 Guide kódu** (Handout 3, oddíl 5)
Změkčit tón (guide kódu: 4× *must*, 8× *never*, 5× *always*, mnoho *only*; STRUCTURE v mnou viděné verzi s kapitolami 0 až 7 má 7/10/2/30), přepsat 2.1, 2.5, 2.6, 3.5, 4.2, 4.4, 5.1, 5.2, 6.4, 7.7, 10 podle rozhodnutí, upravit šablony
(`Args`/`Returns`, `# Annotations`, titulek poznámek), opravit odkazy, doplnit 14.2, rozhodnout o číslech a ukázkách, najít v jiných dokumentech starou větu, že `_DESIGN_NOTES` zapisují změny.

**6.3 `README_GUIDE_COLLABORATION.md` a Workflow**
Úmluva (oddíl 1 tohoto handoutu), pravidlo „dávky se číslují“, rozpor kapitola 13.3 guide kódu (oprava celého souboru, `apply_*.py --dry-run`) proti Workflow (jen `patch_round_N.py` bez `--dry-run`).
`create_files`: prázdný obsah zapíše jeden `\n` (pro `py.typed`), chybí `--dry-run`, název dávky je pevná konstanta.

**6.4 Zbylé šablony** na `.tmpl` a tokeny: `conftest` a `test_public_api` (`PACKAGE_NAME` na `@@IMPORT@@`, MANIFEST to hlídá jako „pending“), `patch`, `create_files`, šablony pomocných README a kódové šablony.

**6.5 README** (z přepisu chatu o README, čteno výběrově): galerie `README_MODES`, lehká karta pro pravidla, README pro `protocols/` a malé `tools/`, hub README pro kotvu, sdílené části obou guide,
duplicitní emoji, limit délky, vstupní `README_GUIDE.md`.

**6.6 Úvodníky a briefy:** pro kód, testy (`TESTS_BRIEF` existuje) a dokumentaci a upload; „balíčky pro vlákno“ jako tabulka (co přiložit při které práci).

**Mimo toto vlákno:** `src` (Handout 6), hlavní README a `README_GUIDE.md` (nakonec), zkušební běh celé nové knihovny.

---

## 7. Kontrolní seznam na konec (až je vše vygenerováno)

* **Tón.** Projít *must*, *never*, *always*, *only* a tučné pravidlové věty; formulovat „zkontroluj, jestli“ místo povinnosti; ke každému pravidlu *kdy ne*.
* **Odkazy a kotvy.** Po přesunech vedou skoro všechny odkazy mezi guidy na staré složky (`../code_guides/`, `../tests_guides/`, `../readme_guides/main_readmes/`, `structure_guides`).
  Jeden skript přepíše odkaz podle jména cíle a pak **ověří, že cíl i kotva existují**. K tomu lze zobecnit `check_docs.py` (viz oddíl 8). Dělat až poté, co je rozhodnuto, kde žijí šablony (5b).
* **Přípony a tokeny.** Slovo `.template` a staré cesty v textech: pravidlo 1 v kapitole 3 guide struktury, zdroje v `MANIFEST`, Workflow (`patch.template.py`, `create_files.template.py`), guide testů (`*.template.py`),
  kapitola 14.2 guide kódu, `README_MAIN.template.md`, `TESTS_BRIEF`. Šablony se `<…>` proti `@@…@@`.
* **Zbytky.** `README_MAIN` ve dvou verzích, `MANIFEST.tmpl`, `structure/tools`, prázdné nebo zastaralé řádky „Status: round N“ a značky ⏳ a 🟡 v hlavičkách guide, „Open questions“ s vyřešenými body.
* **Rozpory mezi guidy.** Kód 13.3 proti Workflow; `TODO(simplibs)` proti zákazu `TODO` v kódu; stará věta o `_DESIGN_NOTES`; `README_GUIDE_PROJECT` a `README_GUIDE.md`, na které guide odkazují a které neexistují;
  Handout 4 tvrdí, že `check_links` existuje, Handout 3, že nebyl (viz oddíl 8).
* **Fakta na více místech** (kapitola 7 guide struktury): verze Pythonu v pěti místech vč. klasifikátorů, `fail_under`, verze GitHub Actions, seznam závislostí, názvy chyb.
* **Ukázky README** jsou snímky skutečných README: sedí se současným guide (čtyři odznaky, odkaz zpět nahoru, blok About, Python 3.14)?
* **Konce řádků.** Všechny soubory v `docs/` mají LF.
* **Bezpečnost.** Starting pack měl v `__DOC__` soubory s tokenem a recovery kódy. Stav zneplatnění **nevím**; ověřit a tyto soubory nikdy nepřikládat do chatu.
* **Audit před 1.0.0** (ne guide): body z Handoutu 3, oddíly 6 a 7 (Params/Return, historie v poznámkách, kotva `# Outers`, `error_name` s mezerami, smíšené CRLF, trasování `"simplibs/"`).

---

## 8. Staré podklady z `01_initial_attempt`: verdikt

* **`README_GUIDE_PROJECT.md`** je nahrazen guide struktury a vydání; archivovat. Dřív než se smaže, ověřit, zda nové texty obsahují: tabulku „Things that agree“ (7 řádků), kontrolní seznam před vydáním (9 bodů),
  tabulku „Gotchas“ (6 řádků: `py.typed` a `package-data`, setuptools 77, `pytest>=9.0` kvůli `subtests`, cizí `dev` závislost, odznak „no status“, 11 z 12 názvů chyb), příkazy pro ověření `py.typed` v kole
  (`pip wheel . --no-deps`, `zipfile -l`), příkaz `grep` pro porovnání závislostí s importy a pravidla changelogu (každé veřejné jméno, přesné počty, popsané chování, žádná tvrzení o jiných knihovnách, datum vydání).
  V patchi 4.6 z vlákna o struktuře jsem z těchto pravidel viděl jen část; finální verzi neviděl jsem.
* **`konvence kodu.md`** je krátký soupis konvencí psaný v první osobě a překrývá guide kódu. Jeho věta, že `_DESIGN_NOTES` zapisují i změny oproti staré verzi, **odporuje** pozdějšímu rozhodnutí; archivovat a nepředávat AI.
  Zbytek (číslované kroky, `# Outers`/`# Inners`, `_validations`, `_validate_call=False`, pravidla a akce, `Final[frozenset]`, root `__init__`) porovnat s guide kódu.
  Odstavec „princip, který se mi líbí“ (`is_path_readable` skutečně otevře soubor místo `os.access`) je návrhová poznámka k `path` a `file`, ne pravidlo guide.
* **`check_docs.py`** není nahrazen a je zárodkem kontrol v `src` (Handout 6). Umí odkazy a kotvy (`headings_of`, `links_of`, `github_slug`), jména chyb v kódu proti dokumentaci a veřejná jména z `__all__`.
  Slepá místa: čte jen `docs/README_*.md` v jedné úrovni (guide struktury počítá s podsložkami), jeden prefix, žádné cizí odkazy, nehlídá `TODO(simplibs)` ani `<…>`; `TYPE_CHECKING` je naimportováno a nepoužito.
* **Handout 3** (přiložen třikrát, vždy stejný) platí dál pro guide kódu. **Handout 4** v0 a v1 nahrazuje tento handout.

---

## 9. Co přiložit

* Celá složka `docs/` jako zip (aktuální stav) a tento handout.
* `HANDOUT_3_FINAL_GUIDE.md` a `HANDOVER_from_tests.md`.
* Pro 6.1: `patch_css_tests_1.py` a výsledek běhu, kdyby existoval.
* Neposílat: přepisy chatů, soubory s tokeny nebo kódy, kód knihoven (kromě pilotu).

## 10. Co jsem neviděl

Finální `README_GUIDE_STRUCTURE.md` (viděl jsem verzi s kapitolami 0 až 7 a 4.8 až 4.10), `README_GUIDE_RELEASE.md` (znám jen shrnutí z chatu),
přejmenované šablony, obsah guide kódu a testů v aktuální podobě a obsah všech ukázek. Nic z toho jsem nespouštěl: kontroly odkazů a dávek v tomto handoutu nejsou provedené.
