# Dotaz:

Ahojky :-)
přecházíme do tohoto vlákna z minulého, protže bylo už moc obsáhlé, a tedy i když jsi mi na konci psal aby jsem ti nepředával celý chyt z minulého vlákna, že mi namísto něj vytvoříš handout, tak na něj už nám nevybil kredit, a tedy v tu chvíli to uděláme takto, že ti raději nahraji celou naší předchozí konverzaci a ty si ji prosím přečti tak aby jsi byl v obraze a dokázal dobře navázat na to vše co tam bylo řešeno.
A tedy kromě toho ti nahrávám i soubory které na konci jsi zmínil že by se t hodili.
A tedy ty se se vším seznam a napiš zda bys potřeboval ode mě ještě něco dodat a pak tedy vymisli plán pro toto vlákno :-)
S tím  že teď už je půl pátáý a mám před vycházkou, takže klidně můžeme spotřebovat na toto úvodní seznámení celý krredit a pokračovat tedy budeme až se zase obnoví :-)

A ted úkolem je dostat se od stavu kde jsme přestali tak abychom mohli na to navázat a pokračovat v tomto vláknu takto s čistým štítem :-)

A tedy zde je chat který si asi přečti jako první:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/chat.md

Zd ejsou zipi s odcs a src:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/docs.zip
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/src.zip

Zde je poslední plan a handout č. 5 - tedy starší ale chtěl jsi ho také poslat:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/PLAN_SRC_THREAD.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/HANDOUT_5_DOCS_UPDATE_2.md

Zde je aktuální payproject:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/pyproject.toml

A zde pak na ukázku aktuální verze _create_files.py  a její textový banch pro který mi připravuješ dávky pro nové souboy - s tím že pro přepisi používámš vlastní skripty, a tedy přidávám ten poslední jen pro ukázku:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/_create_files.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/_create_files_batch.txt
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/apply_src_21.py

a tedy to by pro úvod mělo být dostačující - a jak už jsem napsal - počítám že títm čtením kredit vypotřebuješ - a ted yje to očekávané a chtěné řešení tak aby až se k praáci po obnově kreditu vrátíme, vše jsi měl v paměti a přirozeně jsme mohli navázat jako kdybychom byli v tom předchozím vláknu, ale s takto s trochu vyčištěným štítem :-)

A ted yjak už jsem napsal - vše si prostuduj a napiš zda by se ti hodilo abych ti ještě něco doposlal a tedy vymysli plád dalších kroků pro toto vlákno :-)

# Claude:

Ahoj! Jdu se do toho pustit: nejdřív si přečtu skill pro čtení souborů a pak chat, zipy a skripty.

Říkám jen stručně: dočetl jsem chat a teď zkouším kód a `MANIFEST` z `src.zip` a kontroluju, co v balíčku chybí. Pak napíšu shrnutí a plán.

Stav je ověřený. Skript 23 už je v kódu aplikovaný, takže argument přebíjející jméno složky je pryč.

## Co jsem přečetl
- **`chat.md`** celý: rozhodnutí z bloků A až F, skripty 21 a 22, dávku 03, tvoje výstupy ze spuštění i diskusi o zrušení argumentu `new`.
- **`PLAN_SRC_THREAD.md`, `HANDOUT_5_DOCS_UPDATE_2.md`, `pyproject.toml`, `_create_files.py`** (z kontextu).
- **`src.zip`** jsem rozbalil na kopii a spustil.
- **`_create_files_batch.txt`** jsem prolistoval (14 souborů, dávka 03) a z `apply_src_21.py` přečetl jen začátek (seznam přesunů). `docs.zip` jsem rozbalil, ale otevřel jen vybraná místa.

## Co se potvrdilo
- `derive_name_tokens` funguje: `simplibs-extractor-html` dá `extractor-html` / `extractor_html` / `EXTRACTOR_HTML`, `simplibs-guide` dá `guide`. Špatná jména (`extractor`, `simplibs-Foo`, `simplibs-class`) končí `GuideError` se správným kódem. Spouštěl jsem to přes `PYTHONPATH=src`, ne přes `pip install`.
- **Skript 23 je v `src.zip` už aplikovaný.** Chyba o prefixu říká „the name of a library is always the name of its folder“. Zrušení argumentu `new` je tedy fakticky přijaté; v plánu ho jen přepíšu z 🟡 na ✅.
- `MANIFEST.toml` se načte a všechny zdroje šablon existují. Výjimka je záměrná: zip skript má `status = "pending"` a zdroj `scripts/create_code_zip.py.tmpl` ještě neexistuje.
- `init.py.tmpl` je opravený (skript 22).
- `logic_function.py.tmpl` má řádek `from ..<package> import <Name>`, což je moje dřívější oprava odhadem.
- Konce řádků ve zkoušených souborech jsou LF.

## Co chybí nebo na co dát pozor
1. **`README.md` v kořeni neexistuje**, a `pyproject.toml` na něj ukazuje (`readme = "README.md"`). Bez něj `pip install -e .` ani `pip wheel` neprojdou. Stačí zástupný soubor.
2. **`cli/` ještě není**, takže příkaz `simplibs-guide` z `[project.scripts]` po instalaci spadne. `fail_under = 100` zatím nesedí, protože nejsou testy.
3. **Kořenový `__init__.py` a `__main__.py`** jsou prázdné nebo chybí. Exporty doplníme na konci.
4. **`package-data` s tečkovými šablonami** jsem ověřil jen u setuptools 68. U tebe zkus `pip wheel . --no-deps` a `python -m zipfile -l <kolo>.whl` a hledej `.gitignore.tmpl`.
5. **Zbylé body:**
   - `README_GUIDE.md` zmiňuje `check_docs.py`, který v `src` není.
   - `STRUCTURE` pořád zmiňuje `_create_code_zip.py`, což sedí s `MANIFEST`.
   - Staré kopie `_create_code_zip.py` v `docs/readme/` a `docs/tests/` v `docs.zip` už nejsou, takže dvě staré kopie jsou pryč.
6. **Handout 5 je zastaralý**: počítá s „dalším skriptem 21“, ale použité jsou 21, 22 a 23, dávka 03. **Další skript je 24, další dávka 04.**
7. **Soubor `_create_files.py`, který jsi nahrál, je starší verze** (bez `--dry-run`, napevno `_create_files_batch.txt`). Šablona v `src` je novější. Až budeš u počítače, můžeš ho v kořeni nahradit šablonou.

## Navržený plán vlákna
| Krok | Co | Poznámka |
|---|---|---|
| 0 | Aktualizovat `PLAN_SRC_THREAD.md` (stav, čísla 24/04, `GuideError` + `names` ✅, argument zrušen ✅) | malý skript nebo nový soubor |
| 1 | Zástupné `README.md` a ověření kola (`pip wheel`) | 5 minut u tebe |
| 2 | `logic/manifest/`: načtení `MANIFEST.toml`, nalezení šablon přes `importlib.resources`, `status = "pending"`, `[[folder]]` | dávka 04 |
| 3 | `logic/scaffold/`: plán souborů, tokeny, kontrola `@@…@@`, zápis (přeskočit existující, `--force`, `--dry-run`) | dávka 05 |
| 4 | `cli/`: `new` (cesta, `--yes`, `--dry-run`, `--force`) a `run_cli`; první ruční zkouška do `simplibs-test-lib` | dávka 06 |
| 5 | `logic/check/`: `Finding`, jedna funkce na jednu kontrolu, seznam ručních bodů, příkaz `check` | dávky 07+ |
| 6 | Zip skript pro `__DOC__/_tools` a odpojení `pending` | vlastní seznam vyloučeného + test proti `.gitignore.tmpl` |
| 7 | Kořen balíčku (`__init__`, `__main__`), testy, složka v `docs/` o `src`, README příkazů, CHANGELOG, `0.1.0` | podle kreditu |

## Co bych ještě potřeboval
- **Nic povinného.** S tím, co mám, můžu začít krokem 0 a 2.
- **Užitečné, ale ne nutné:** výstup `pip wheel . --no-deps` s výpisem kola, abych věděl, že tečkové šablony jedou. Nebo ukázku jedné hotové knihovny (např. `simplibs-exception`: `__init__.py` a `tests/`), kdybych měl psát kořen a testy podle skutečného vzoru.
- **Jedno rozhodnutí na rozjezd:** zástupné `README.md` zatím jako jednu větu, nebo rovnou první verze podle šablony `README_MAIN`? Doporučuju jednu větu, plné README patří do dokumentace. Když neřekneš nic, udělám jednu větu.

Hezkou vycházku, na dalším kroku navážu, až se kredit obnoví :-)

# Dotaz:

Super a díky moc :-)
A tedy zatím jen plníme data a ještě ani nemáme testy, takže hlavní README mám zatím jen jako prázdný soubor a mám ho v plánu dělat až úplně na konec až bude hotové vše a bude jasné co má i hlavní readme obsahovat - ale pokud by bylo třeba pak i pro souštění testů na kody ze src složky tak ho samosebou můžeme vytvořit ještě před ními a pak ho jen případně rozšiřovat, či upravovat .-)

A tedy zde je výpis pro pip wheel . --no-deps:
(.venv) PS G:\!!!PYTHON\simplibs\LIBS\00-02__GUIDE\simplibs-guide> pip wheel . --no-deps
Processing .\.
  Installing build dependencies ... done
  Getting requirements to build wheel ... done
  Preparing metadata (pyproject.toml) ... done
Building wheels for collected packages: simplibs-guide
  Building wheel for simplibs-guide (pyproject.toml) ... done
  Created wheel for simplibs-guide: filename=simplibs_guide-0.1.0-py3-none-any.whl size=31096 sha256=7870c8f0a927f425bd7e582526c6b77b1e7c7ee21b1c2b3ed768b87fcdc29ea2
  Stored in directory: C:\Users\Sudip2708\AppData\Local\Temp\pip-ephem-wheel-cache-araz8hbm\wheels\e0\15\4e\aa0674b3e1d1ce1fe4095e1820b5fc05aba1a4302e4535248b
Successfully built simplibs-guide

A tedy s navrženým postupem plný souhlas a tedy můžeme se klidně rovnou pustit i do díla :-)
A tedy kdykoliv by se ti cokoliv ode mě hodilo vidět a nebo vědět, píš a ptej se - rád ti na vše odpovím a vše poskytnu, tak aby jsi nemusel odhadovat a měl k tomu odemě více podkladů :-)

# Claude:

Wheel se sestavil. Ve výpisu ale není seznam obsahu, takže tečkové šablony zatím nepotvrzuju. Začínám krokem 2 (`logic/manifest/`): nejdřív si prohlédnu styl už napsaného kódu, ať nová dávka sedí.

Styl znám a rozhodl jsem se pro malý návrh: `Manifest` jako `TypedDict`, čtyři raisery v `_validations/`, neaktivní položky (`pending`) se při načtení vynechají. Píšu dávku 04.

# Dotaz:

Super a díky moc .-)

A tedy opět se nám vyčerpal a obnovil kredit - takže jen poprosím aby jsi navázal a pokračoval dál :-)

# Claude:

Navazuju: dávku rozbalím na kopii a zkusím. Při psaní jsem si všiml chybného importu v `load_manifest.py` (`.._helpers` místo `._helpers`), tak ho nejdřív opravím.

Navázal jsem krokem 2 plánu: `logic/manifest/` je napsaná a zkoušená, jen jsem ji nespouštěl na tvé složce. Přikládám `manifest_batch_04.txt` a aktualizovaný `PLAN_SRC_THREAD.md`.

**Co dávka 04 obsahuje (17 souborů)**
- `load_manifest(templates_root=None)` přečte `MANIFEST.toml`, zkontroluje ho celý a vrátí `Manifest`: tokeny, aktivní šablony a složky. Položky se `status = "pending"` vynechá.
- `find_templates_root()` najde složku `templates/` přes `importlib.resources`.
- Čtyři raisery v `_validations/`, vždy jako `GuideError`:
  - `GUIDE_MANIFEST_MISSING_ERROR`
  - `GUIDE_MANIFEST_UNREADABLE_ERROR`
  - `GUIDE_MANIFEST_ENTRY_ERROR`
  - `GUIDE_TEMPLATE_MISSING_ERROR`
- Kontroluje se:
  - existence `[tokens]` a `[[template]]`;
  - tvar každé položky;
  - známý `kind` a `status`;
  - že `empty` nemá `source` a ostatní druhy ho mají a soubor existuje;
  - cesty bez absolutních cest a `..`;
  - že žádný `target` není dvakrát.

**Co jsem ověřil na kopii**
- Skutečný manifest se načte: 13 aktivních šablon, složky `docs` a `__DOC__/_tools`, tokeny `NAME`, `IMPORT`, `UPPER`, `YEAR`, `ABOUT`. Pending zip skript v seznamu není.
- Zkoušel jsem 12 chybných manifestů a každý skončil očekávaným kódem chyby. Import vyšel v obou pořadích (nejdřív `_validations`, nebo nejdřív `_helpers`).
- Hlášku u chybějícího `source` jsem po zkoušce zpřesnil na „missing or is not a text“.
- Nezkoušel jsem pod Windows, na tvé složce ani s `pip install`.

**Dvě rozhodnutí, která si můžeš odmítnout**
1. `Manifest` je `TypedDict`. Entry zůstávají obyčejné slovníky jako v TOML, třída s metodami by nic nepřidala. Kdybys chtěl `dataclass`, předělám to teď, než na tom stojí `scaffold`.
2. Vlákno `_helpers` ↔ `_validations` je kruhové (`read_manifest_file` volá raisery a `validate_template_entry` čte konstanty). Funguje, ale závisí na pořadí řádků v `__init__.py`. Kdyby ti to vadilo, přesunu konstanty do vlastní složky.

**Dvě poznámky k plánu**
- Skripty 21 až 23 máš spuštěné, další skript je **24**, další dávka **05**.
- Zástupné `README.md` jsem nevytvářel, máš ho prázdné a stačí to. `pip wheel` prošel, ale výpis nemá seznam obsahu. Až budeš chtít, spusť `python -m zipfile -l simplibs_guide-0.1.0-py3-none-any.whl` a hledej `templates/files/.gitignore.tmpl` a `.gitattributes.tmpl`.

**Jak dávku nasadit**
Obsah `manifest_batch_04.txt` dej do `_create_files_batch.txt` a spusť `python _create_files.py`. Pokud tam soubory už jsou, starý skript je přepíše bez ptaní, takže radši spusť nejdřív `git status`.

**Další krok, když souhlasíš:** `logic/scaffold/` (dávka 05). Bude mít plán souborů z manifestu, doplnění tokenů, kontrolu nezbylých `@@…@@` a zápis s přeskočením existujících souborů, `--force` a `--dry-run`. Do té doby se mě klidně zeptej na cokoli kolem dávky 04.

# Dotaz:

Super a díky moc :-)

A tedy poprosím pokračuj :-)

# Claude:

Navazuju na `scaffold`. Nejdřív si ověřím, jak přesně `MANIFEST.toml` a šablony definují druhy souborů a tokeny, ať kód nic neodhaduje.

Krok 3 plánu je hotový: `logic/scaffold/` je napsaná a zkoušená na kopii, ale nespouštěl jsem ji na tvé složce ani pod Windows. Přikládám `scaffold_batch_05.txt` (17 souborů) a aktualizovaný `PLAN_SRC_THREAD.md`, kde další dávka je **06** a další skript **24**.

**Co dávka obsahuje**
- `plan_scaffold(folder_name, year, templates_root=None)` sestaví celou knihovnu v paměti: jména z názvu složky, tokeny dosazené do obsahu i do cílů, obsah každého souboru podle druhu. Nic nezapisuje.
- `write_scaffold(root, plan, *, force, dry_run)` zapíše plán a vrátí `ScaffoldReport` se čtyřmi seznamy: složky, vytvořené, přepsané a přeskočené soubory.
- `scaffold_library(folder, *, force, dry_run, year, templates_root)` spojí oba kroky. Jméno knihovny je jméno složky (po `resolve()`, takže `.` funguje).
- Nové chyby:
  - `GUIDE_UNKNOWN_TOKEN_ERROR` pro překlep v tokenu.
  - `GUIDE_TARGET_CONFLICT_ERROR` pro soubor tam, kde patří složka, nebo naopak.
  - `GUIDE_ABOUT_MISSING_ERROR`, protože šablonu pro `ABOUT` manifest nevypisuje.

**Co jsem ověřil**
- Zápis do prázdné složky vytvoří 13 souborů a obě složky (`docs`, `__DOC__/_tools`). Druhé spuštění všech 13 přeskočí, `force` všech 13 přepíše.
- `dry_run` nezapíše nic, ani složku, která neexistuje, a jeho report vychází stejný jako ostrý běh.
- Ve výsledku nezůstal žádný `@@TOKEN@@` ani znak CR. `LICENSE` má rok 2026, `pyproject.toml` správné jméno a `py.typed` je prázdný.
- Vygenerovaný `_create_files.py` má výchozí `_create_files_batch.txt` a `.gitignore` má `/_create_files*`.
- Při souboru místo složky, složce místo souboru a souboru jako rodiči cesty skončí všechno chybou dřív, než se cokoli zapíše. Špatná jména (`extractor`, `simplibs-Foo`) nevytvoří ani složku.

**Dvě poznámky**
1. Rozdíl mezi `tokens` a `fill` scaffold nepoužívá, oba se zapisují stejně. Teprve `check` bude u `fill` tolerovat `TODO(simplibs)` a u `tokens` ne.
2. Zástupný zip skript `_create_code_zip.py` se zatím nezakládá, protože má v manifestu `status = "pending"`. Nevytvoří se tedy ani nic navíc v `__DOC__/_tools`, jen prázdná složka.

**Jak nasadit:** stejně jako dávku 04, obsah do `_create_files_batch.txt` a `python _create_files.py`. Ostrý běh na tvém stroji jde zatím jen přes `python -c` s `PYTHONPATH=src`, příkaz `new` ještě neexistuje.

**Další krok:** `cli/` (dávka 06), tedy `run_cli`, příkaz `new` (cesta, `--yes`, `--dry-run`, `--force`) a `__main__.py`. Před zápisem ukáže jména `NAME`, `IMPORT` a `UPPER` a počká na potvrzení. Dotaz k výpisu: má jít výchozí výstup česky, nebo anglicky jako zbytek guide? Doporučuju anglicky (hlášky `GuideError` už jsou anglicky); když neřekneš nic, použiju to.

# Dotaz:

Super a díky moc :-)

A tedy poprosím pokračuj :-) A co se týká jazyku, tak určitě vše anglicky :-)

# Claude:

Jedu na `cli/` (dávka 06), vše anglicky. Nejdřív zkontroluju, co už je v kořeni balíčku a jak vypadá `GuideError`, ať `run_cli` správně zachytí chyby.

Kořen balíčku je prázdný a `__main__.py` neexistuje, takže ho dávka vytvoří. Píšu `cli/`.

Chyba je jen v mém testu (relativní `PYTHONPATH` po `cd` a `sh` bez `PIPESTATUS`), spouštím znovu v `bash` s absolutní cestou.

Krok 4 plánu je hotový: `cli/` s příkazem `new` je napsaná a zkoušená přes `python -m simplibs.guide` na kopii. Přikládám `cli_batch_06.txt` (8 souborů) a aktualizovaný `PLAN_SRC_THREAD.md`, další dávka je **07**, další skript **24**.

**Co dávka obsahuje**
- `run_cli(argv=None) -> int` je jediné místo, které mění chyby na návratové kódy:
  - 0 hotovo;
  - 1 `GuideError` nebo odpověď „ne“;
  - 2 špatné použití (z `argparse`);
  - 130 Ctrl+C.
  
  `GuideError` se vypíše na `stderr` i s radou.
- Příkaz `simplibs-guide new [folder]` má volby `--yes`/`-y`, `--dry-run` a `--force`. Složka je výchozí aktuální.
- Pořadí je: odvodit jména (špatné jméno skončí chybou dřív, než se cokoli zeptá), ukázat `NAME`, `IMPORT`, `UPPER`, zeptat se, zapsat, vypsat report. Dotaz se přeskočí s `--yes` a u `--dry-run`, který nic nezapisuje.
- Odpověď je výchozí „ne“: prázdný řádek, překlep nebo zavřený vstup (rouro, skript) nic nezapíše. Pro skript je tu `--yes`.
- `__main__.py` v kořeni balíčku (`python -m simplibs.guide`) a vše je anglicky, jen ASCII, aby se výpis zobrazil stejně i v konzoli Windows.

**Co jsem ověřil**
- `--help` a chybějící příkaz (kód 2), `--dry-run` (nic nezapíše), zavřený vstup (kód 1, nic nezapíše), odpověď `y` (13 souborů, kód 0), druhý běh (13 přeskočeno s nápovědou na `--force`), `--force` z aktuální složky a špatné jméno složky (kód 1, nic nevznikne).
- Po druhém běhu, kdy nic nevzniklo, jsem opravil zbytečné „Next: …“.
- Nezkoušel jsem nainstalovaný příkaz `simplibs-guide` ani pod Windows. To je bez sítě nebo tvého stroje neověřitelné. Zkus po nasazení `pip install -e .` a pak `simplibs-guide new --dry-run` v testovací složce `simplibs-test-lib`.

**Jedna poznámka**
Chyba zápisu na disk (např. práva k souboru) není `GuideError` a skončila by tracebackem. Do 0.1.0 bych ji nechal, nebo mohu přidat jednu větu v `write_scaffold`. Dej vědět.

**Další krok** je `logic/check/` (dávka 07) a příkaz `check`. Rozsah z bloku D už je rozhodnutý: soubory z manifestu, shoda kopií se šablonou, nezbylé značky (`TODO(simplibs)`, `@@…@@`, `<…>`, `<!--`) a verze Pythonu a rok v `LICENSE` proti `CHANGELOG`. Jedna otázka k výpisu: mají se ruční body z kap. 8 `STRUCTURE` (zelené CI, skutečné datum, wheel s `py.typed`) tisknout vždy na konci, i když nálezů není? Doporučuju ano, vždy jako krátký seznam „to check by hand“. Když neřekneš nic, udělám to tak.

# Dotaz:

Super a díky moc :-)

A tedy poprosím pokračuj jak navrhuješ :-)

# Claude:

Navazuju krokem 5 (`logic/check/`). Nejdřív si přečtu kap. 8 `STRUCTURE` a šablony, ze kterých se čtou fakta, ať kontroly sedí na to, co guide skutečně slibuje.

Rozsah je jasný. Píšu dávku 07 (doména `check` a příkaz `check`) a skript 24, který přidá příkaz do hotového parseru.

Našel jsem jednu chybu v hloubce importu (`.....errors` místo `....errors`) a špatně seřazený import v `scan_texts`. Opravím je, přidám soubory příkazu `check` a sestavím dávku.

Teď skript 24 podle šablony `patch.py.tmpl` a zkouška celého řetězu na kopii: dávka, `--dry-run`, ostrý běh, druhý běh.

Krok 5 je hotový: doména `logic/check/` a příkaz `simplibs-guide check [folder]`. Zkoušel jsem to jen na kopii, na tvé složce a pod Windows ne. Přikládám `check_batch_07.txt` (34 souborů), `apply_check_24.py` a aktualizovaný `PLAN_SRC_THREAD.md`; další skript je **25**, další dávka **08**.

**Pořadí nasazení**
1. Obsah `check_batch_07.txt` dej do `_create_files_batch.txt` a spusť `python _create_files.py`.
2. Spusť `python apply_check_24.py --dry-run` a pak bez `--dry-run`. Skript přidá `check` do parseru a doplní tři hotové soubory v `cli/`. Druhý běh už jen hlásí „already applied“.

**Co `check` zkoumá (10 kontrol)**
- Každá kontrola je jedna funkce a vrací nálezy s ID ve tvaru `jméno-kontroly:cesta`, např. `missing-file:README.md`.
- Soubory:
  - existují všechny soubory z manifestu (`_create_files*` a `__DOC__/` se nevyžadují);
  - kopie a prázdné soubory (`.gitignore`, `.gitattributes`, `tests.yml`, `py.typed`) jsou stejné jako šablony;
  - `src/simplibs/__init__.py` nesmí existovat.
- Zbytky: `@@…@@` a `TODO(simplibs)` v celé složce, `<!--` a `<PLACEHOLDER>` v README a CHANGELOG.
- Fakta:
  - verze v `pyproject.toml` odpovídá nejnovějšímu vydání v CHANGELOG;
  - nejnižší Python sedí napříč `requires-python`, odznakem, větou „Requires Python“ a maticí `tests.yml`, a klasifikátory pokrývají celou matici;
  - rok v `LICENSE` odpovídá roku nejnovějšího vydání.
- Výstup: nálezy a pak vždy seznam „To check by hand“ (6 bodů z kap. 8). Kód je 0 bez nálezů, jinak 1; chybná cesta nebo jméno složky skončí `GuideError`. Nic se neopravuje.

**Co jsem ověřil**
- Na čerstvé kostře našel 9 nálezů, samé nedodělky (TODO, komentáře, zástupné značky). Na uměle „dokončené“ knihovně bylo 0 nálezů a kód 0.
- Do knihovny jsem vložil 13 chyb: chybějící soubor, tři neidentické soubory, namespace `__init__`, token, komentář, placeholder a rozbité verze, Pythony a rok. Všech 13 se našlo se správným ID. Skript 24 prošel řetězem `--dry-run`, ostrý běh, druhý běh.

**Poznámky a omezení**
1. `<PLACEHOLDER>` je hledání tvaru `<slovo>` bez lomítka a bez známého HTML tagu. Holé `<b>` se čte jako HTML a vynechá se, `<a>` se hlásí.
2. Prohledává se celá složka mimo `.git`, `.venv`, `dist`, `build`, `__DOC__` a podobné. `check` pustěný na samotném `simplibs-guide` by proto hlásil TODO v šablonách; je určený pro knihovny.
3. `docs/*.md` se na komentáře a zástupné značky zatím neprohledávají, jen README a CHANGELOG (kap. 8 mluví jen o nich).
4. `check_library` načítá manifest dvakrát (jednou přes `plan_scaffold`, podruhé pro druhy souborů), a spoléhá přitom na stejné pořadí. Je to záměrně prosté.

**Další krok** je zip skript pro `__DOC__/_tools` (dávka 08, odpojení `pending`). Rozhodnutí z bloku E už platí: samostatný soubor jen se standardní knihovnou, zabalí složku, ve které leží, nese vlastní seznam vyloučeného (včetně `.git/` a `_create_files*`) a `.gitignore` nečte. Test v guide bude hlídat shodu seznamu s `.gitignore.tmpl`.

Jedna otázka k pojmenování: chceš `_create_code_zip.py`, jak je v manifestu a v guide, nebo kratší `_zip.py`? Doporučuju ponechat `_create_code_zip.py`, ať se nemění texty guide. Když neřekneš nic, použiju to.

# Dotaz:

Super a díky :-)
A tedy název nech _create_code_zip :-)
A poprosím tedy pokračuj dál :-)

# Claude:

Navazuju zip skriptem. Nejdřív zjistím, co o něm říká guide (`STRUCTURE` kap. 6) a co je v `.gitignore.tmpl`, protože seznam vyloučeného v skriptu s ním musí souhlasit.

Řetěz prošel a manifest má teď 14 aktivních šablon. Zkouším zip skript ve vygenerované knihovně, v obou umístěních, a porovnám jeho seznam vyloučeného s `.gitignore.tmpl`.

Seznamy sedí, jediný rozdíl je záměrné `.git`. Předávám soubory a aktualizuju plán.

Zip skript `_create_code_zip.py` je hotový a zkoušený na kopii, bez Windows a bez tvé složky. Přikládám `zip_batch_08.txt` (šablona skriptu), `apply_zip_25.py` (odpojí `pending` v `MANIFEST.toml`) a aktualizovaný `PLAN_SRC_THREAD.md`. Další skript je **26**, další dávka **09**.

**Nasazení v tomto pořadí**
1. Obsah `zip_batch_08.txt` do `_create_files_batch.txt` a `python _create_files.py`.
2. `python apply_zip_25.py --dry-run`, pak bez přepínače. Druhý běh hlásí „already applied“.

**Jak skript funguje**
- Je to jeden soubor jen se standardní knihovnou, kopie se zakládá do `__DOC__/_tools/_create_code_zip.py`.
- Zabalí složku, ve které leží. Když leží v `__DOC__/_tools/`, zabalí celou knihovnu o dvě úrovně výš. Lze zadat i jinou složku argumentem.
- Zip vznikne vedle skriptu pod jménem `<složka>.zip`, takže ze `__DOC__/_tools/` nic nezanese do repozitáře. Změna přes `-o`.
- Cesty v zipu začínají přímo ve zabalené složce, bez horní složky. Tak vypadají tvoje `docs.zip` a `src.zip`.
- Má `--dry-run`, který vypíše soubory. Pořadí je pevné.
- Vyloučený seznam je v souboru napsaný natvrdo a `.gitignore` nečte: `.git`, `.venv`, `__DOC__`, `__NEW__`, `__pycache__`, `dist`, `build`, `*.egg-info`, `.idea`, `.pytest_cache`, `htmlcov`, `*.pyc/pyo/pyd`, `*.zip`, `.coverage*`, `.DS_Store`, `Thumbs.db`, `.env` a `_create_files*` jen v kořeni.

**Co jsem ověřil**
- Na vygenerované knihovně se podstrčenými nechtěnými soubory (`.venv`, `.git`, `dist`, `__DOC__`, `.env`, starý zip, `*.egg-info` aj.) neuniklo nic. `src/_create_files_keep.txt` se zabalil správně, protože vyloučení platí jen pro kořen.
- Kopie ve složce `src/` zabalila `src.zip` a při druhém běhu se starý zip do nového nebalí.
- Špatná složka skončí chybou `argparse`.
- Seznam skriptu jsem programově porovnal s `.gitignore.tmpl`: složky, soubory i kořenové vzory sedí, jediný rozdíl je záměrné `.git`. Tuto kontrolu přepíšu na test ve vláknu testů.
- `check` po přidání skriptu hlásí 0 chybějících nebo odlišných souborů.

**Poznámky**
1. `patch.py.tmpl` neumí smazání řádku, když je nový text součástí starého (hlásí „both old and new“). Obešel jsem to delším hledaným textem a stálo by za to to jednou opravit v šabloně, až bude vhodná chvíle.
2. Řádek tabulky ve `STRUCTURE` (kap. 6) říká jen „packs a folder into a zip“. Nepopisuje pravidlo o umístění zipu a o cestách bez horní složky. Doporučuju doplnit jednu větu při tvorbě složky `docs/` o `src`.

**Další krok** je (dle plánu) testy nástrojů, ale ty jsou podle tvých tří vláken zvlášť. V tomto vlákně zbývá: kořen balíčku (`__init__.py` s `__all__`, `_DESIGN_NOTES`), složka v `docs/` o `src`, README příkazů, CHANGELOG a `0.1.0`. Doporučuju nejdřív kořen balíčku a pak testy v dalším vlákně. Mám pokračovat kořenem `__init__.py`? Když neřekneš nic, udělám ho jako další krok.

# Dotaz:

Super a díky moc a poprosím pokračuj dál :-)

# Claude:

Navazuju kořenem balíčku. Nejdřív zjistím, co guide a šablony říkají o kořenovém `__init__.py` (veřejné jméno, `__all__`, `_DESIGN_NOTES`), ať ho nepíšu od oka.

Kořen balíčku je hotový a zkoušený na kopii. Přikládám `root_batch_09.txt` (3 soubory) a aktualizovaný `PLAN_SRC_THREAD.md`; další skript je **26**, další dávka **10**.

**Co dávka dělá**
Přepíše tři dosud prázdné soubory: kořenový `__init__.py`, `logic/__init__.py` a `templates/__init__.py`. Šlo je dát dávkou, protože v tvé složce jsou prázdné.

**Veřejné jméno kořene (9 jmen)**
- `plan_scaffold`, `scaffold_library`, `write_scaffold` a typy `ScaffoldPlan`, `ScaffoldReport`.
- `check_library` a typ `Finding`.
- `derive_name_tokens`.
- `GuideError`.

Záměrně se neexportují:
- `cli` (spouští se příkazem, ne importem);
- `load_manifest`, `find_templates_root` a `Manifest`, protože manifest je soubor nástrojů samotných a neveřejné jméno jde změnit bez nové hlavní verze;
- `MANUAL_CHECKS`, protože ruční seznam tiskne příkaz.

Poznámky kořene mají registr všeho uvnitř a oddíly „Exports“, „Does NOT Export“ a jednu větu o úrovni 00, jak to chce guide kód (kap. 9.4 a 7.6). `logic/__init__.py` a `templates/__init__.py` mají jen poznámky s registrem.

**Co jsem ověřil**
- Je 9 jmen bez duplicit a všechna existují. `from simplibs.guide import *` přinese přesně `__all__`.
- Kromě `__all__` kořen ukazuje jen sub-balíčky `errors` a `logic`. Ve zkoušce nebyla žádná doméně cizí cesta k `_helpers` nebo `_validations`.
- `new` i `check` po změně fungují stejně a `templates` se pořád najde přes `importlib.resources`.
- Dosud jsem to nezkoušel přes nainstalovaný příkaz ani pod Windows.

**Oprava k minulé zprávě**
Psal jsem, že testy patří do dalšího vlákna. Podle plánu (blok F, krok 6) se testy nástrojů dělají tady a do dalšího vlákna se přesouvá jen to, na co nevystačí kredit. Pokračuju tedy testy.

**Další krok:** testy (`tests/`). Nejdřív si přečtu `docs/tests/` (guide testů a briefy), ať testy sednou na vaše pravidla. Pak je rozdělím do dávek podle domén: `names`, `manifest`, `scaffold`, `check`, `cli`, plus test veřejného API a architektury a porovnání seznamu zip skriptu s `.gitignore.tmpl`, což jsem dnes dělal ručně. Dotaz: máš už pro testy nějaké pravidlo kolem pytest (např. složka na doménu v `tests/`, jména `test_*.py`)? Když neřekneš nic, řídím se tím, co najdu v `docs/tests/`.

# Dotaz:

Super a díky moc .-)

A tedy pokračuj dál .-) A co najdeš v docs je směrodatné - tedy složka tests a soubory začínající test_* a tedy zrcadlová struktura vůči kodu :-)

# Claude:

Začínám čtením `docs/tests/`. Nejdřív přehled souborů a nadpisů, pak důležité kapitoly (zrcadlová struktura, jména, způsob psaní).

# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:

Ahojky :-)
přecházíme do tohoto vlákna z minulého, protže bylo už moc obsáhlé, a tedy i když jsi mi na konci psal aby jsem ti nepředával celý chyt z minulého vlákna, že mi namísto něj vytvoříš handout, tak na něj už nám nevybil kredit, a tedy v tu chvíli to uděláme takto, že ti raději nahraji celou naší předchozí konverzaci a ty si ji prosím přečti tak aby jsi byl v obraze a dokázal dobře navázat na to vše co tam bylo řešeno.
A tedy kromě toho ti nahrávám i soubory které na konci jsi zmínil že by se t hodili.
A tedy ty se se vším seznam a napiš zda bys potřeboval ode mě ještě něco dodat a pak tedy vymisli plán pro toto vlákno :-)
S tím  že teď už je půl pátáý a mám před vycházkou, takže klidně můžeme spotřebovat na toto úvodní seznámení celý krredit a pokračovat tedy budeme až se zase obnoví :-)

A ted úkolem je dostat se od stavu kde jsme přestali tak abychom mohli na to navázat a pokračovat v tomto vláknu takto s čistým štítem :-)

A tedy zde je chat který si asi přečti jako první:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/chat.md

Zd ejsou zipi s odcs a src:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/docs.zip
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/src.zip

Zde je poslední plan a handout č. 5 - tedy starší ale chtěl jsi ho také poslat:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/PLAN_SRC_THREAD.md
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/HANDOUT_5_DOCS_UPDATE_2.md

Zde je aktuální payproject:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/pyproject.toml

A zde pak na ukázku aktuální verze _create_files.py  a její textový banch pro který mi připravuješ dávky pro nové souboy - s tím že pro přepisi používámš vlastní skripty, a tedy přidávám ten poslední jen pro ukázku:
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/_create_files.py
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/_create_files_batch.txt
file:/G:/!!!PYTHON/simplibs/LIBS/00-02__GUIDE/simplibs-guide/_guide/10_final5_src/files/apply_src_21.py

a tedy to by pro úvod mělo být dostačující - a jak už jsem napsal - počítám že títm čtením kredit vypotřebuješ - a ted yje to očekávané a chtěné řešení tak aby až se k praáci po obnově kreditu vrátíme, vše jsi měl v paměti a přirozeně jsme mohli navázat jako kdybychom byli v tom předchozím vláknu, ale s takto s trochu vyčištěným štítem :-)

A ted yjak už jsem napsal - vše si prostuduj a napiš zda by se ti hodilo abych ti ještě něco doposlal a tedy vymysli plád dalších kroků pro toto vlákno :-)

# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



# Dotaz:



# Claude:



