# ITINERÁŘ – rozdělení code-extractoru na jazykové doplňky (návrh na zítra)

Stav: návrh k potvrzení (verze 1). Vychází z dohody: základem zůstává `simplibs-extractor`, kód se rozdělí na dvě
samostatné knihovny (Python, JavaScript), bez zastřešujícího balíčku. Pořadí: **nejdřív ostatní knihovny, potom extractor,
až nakonec samotné rozdělení.** Každý krok má výstup, po kterém jde pokračovat, takže se dá kdykoli zastavit.

## Rozhodnutí, ze kterých plán vychází

| Téma | Rozhodnutí |
|---|---|
| Názvy knihoven | `simplibs-extractor-python` (import `simplibs.extractor_python`) a `simplibs-extractor-javascript` (import `simplibs.extractor_javascript`); složky `LIBS/03-02__EXTRACTOR_PYTHON`, `LIBS/03-03__EXTRACTOR_JAVASCRIPT`. Jména jdou přepsat v jednom místě plánu, než se začne. |
| Systémy profilů | `python` zůstává, `react` se mění na `javascript` (React je uvnitř, TypeScript také). |
| Zastřešující `code-extractor` | zatím ne; kdyby bylo potřeba, přidá se později jako prázdný balíček se závislostmi. |
| Úpravy extractoru | ano: registrace jazyka pro zvýraznění, veřejný `by_suffix`, `testing/assert_profile`. Rozhodne se na místě: stav „zpracováno jen částečně“ a svazky profilů. |
| Tvar kódu při přesunu | **přesouvá se bez přetváření**: vnitřní složky (`logic/python`, `file_rules/python`, `actions/python`…) zůstávají, aby se nemusely měnit relativní importy v desítkách souborů. Zploštění lze zvážit později. |
| Názvy v JS knihovně | předpona `JS_` všude (`JS_BASE`, `js_base`, `JS_TESTS`, `JS_CODE_CLEAN`…), systém se jmenuje `javascript`. |

## Co mít po ruce

- Krok 0: kód code-extractoru tak, jak teď leží u tebe.
- Krok 1: README, kde je `IsIn` (hledat `IsIn` v `docs/rules/`), README s `IGNORE_*` (pravděpodobně `README_PATH_SCANNERS.md`),
  zdroj `PathPartIs.py` a `rules/__init__.py` z `simplibs-path`, `annotations/__init__.py` a `__init__.py` z `simplibs-text`,
  aktuální `pyproject.toml` a `CHANGELOG.md` knihoven `path`, `text`, `rules`, `extractor`.
- Krok 2 a 3: čerstvý `extractor.zip` (stav k dnešku) a jeho aktuální `CHANGELOG.md`.
- Krok 4: dva zipy nových knihoven po tvém přesunu (viz tabulky níže) a tento soubor.

---

## Krok 0 – Zkušební jízda na skutečných knihovnách (malé, ale předchází překvapením)

Kód code-extractoru zatím nikdy neběžel proti skutečným knihovnám `simplibs` (jen proti zástupným). Než se bude přesouvat,
dá se jednou ověřit, že přesouváme něco, co funguje. Navrhuji krátký zkušební skript (napíšu ho; spuštění je jedno kliknutí):
`register_all()`, devět profilů nad malým ukázkovým projektem a kontrola, že nevzniká výjimka z importu.

| Ověří se | Čeho se to týká |
|---|---|
| importy `simplibs.rules` (`Rule`, `Equals`, `StartsWith`, `EndsWith`, `Regex`), `simplibs.path.rules` (`NameIs`, `HasSuffix`) | `file_rules` |
| `ValidationError(context=...)`, `ParamError(exception=...)` | karty |
| `from simplibs.actions import Action`, `create_action` nad funkcemi s `@validate_call`, `Action >> řetěz` s `CLEANUP_WHITESPACE` | `actions`, `presets` |
| `Profile`, `register_profile` (vrací `Profile`), `list_profiles("python")` | `plugin`, `profiles` |

Výstup: seznam případných oprav (jestli něco nesedí, opravím to **před** přesunem, ať se neopravuje na dvou místech).

## Krok 1 – Kontroly (nic se nepíše, jen se rozhoduje)

| # | Kontrola | Rozhoduje se o |
|---|---|---|
| 1a | `IsIn` v `simplibs-rules`: signatura, parametr `strict`, popis (`describe`), chování pro ne-řetězce | zda `one_of` zmizí a nahradí ho `IsIn((…))` (`AnyParentNameIs(IsIn(...))`) |
| 1b | `IGNORE_VCS`, `IGNORE_ENV`, `IGNORE_BUILD`, `IGNORE_GENERIC` v `simplibs-path`: obsah a typ (frozenset? tuple?) proti našim `VCS_DIR_NAMES` (`.git`, `.svn`, `.hg`, `node_modules`, `tmp`), `VENV_DIR_NAMES` (`venv`, `.venv`, `env`, `virtualenv`), `OUTPUT_DIR_NAMES` (`build`, `dist`, `out`) | zda se naše tři konstanty vypustí a použijí se ty z `path` |
| 1c | `PathPartIs` a jak `path` skládá své pravidlo (karta, popis, zabalení funkce) | tvar `AnyParentNameIs` v `path`, aby seděl do stylu knihovny |
| 1d | `text`: kam patří `Span` (`annotations/`), zda `remove_spans` má použít `Sequence[Span]` | drobná úprava `text` |
| 1e | stav testů a dokumentace `extractor` (memory říká: testy rozpracované) | zda se nové věci v extractoru doplní do jeho testovacího vlákna |
| 1f | aktuální verze `path`, `text`, `rules`, `extractor` (lokálně vs. PyPI) | jaké budou nové verze (přidání veřejného API = minor bump) |

Výstup: jedna odpověď s výsledky 1a až 1f a **finálním tvarem** každé úpravy z kroku 2 a 3.

## Krok 2 – Úpravy ostatních knihoven (malé, každá samostatně uzavřená)

Každá úprava se dodá jako balík: kód s `_DESIGN_NOTES` v tvém stylu, poznámky pro testy (jako text), README formou „najdi → nahraď za“,
řádky do `CHANGELOG.md` a nová verze v `pyproject.toml`. Pokud to u tak malých úprav raději rozdělíš na kód → testy → dokumentaci jako obvykle, stačí to říct.

| Knihovna | Úprava | Poznámka |
|---|---|---|
| `simplibs-path` | **nové pravidlo `AnyParentNameIs(rule)`**: některá ze složek nad cestou splňuje pravidlo | nahrazuje `.in_folders()` starého kódu; rozhoduje se o kartách a popisu podle 1c; export v `path.rules` |
| `simplibs-text` | **`Span`** (`tuple[int, int]`, půlotevřený rozsah) v `annotations/`, exportovaný z kořene; `remove_spans` ho použije v signatuře | obě jazykové knihovny ho importují odtud |
| `simplibs-rules` | nic, pokud 1a potvrdí `IsIn`; jinak malé doplnění | rozhodne 1a |

Výstup: tři knihovny s novými verzemi připravenými k vydání (vydání proběhne, až budou hotové i následující kroky).

## Krok 3 – Úpravy extractoru (0.2.0)

| # | Úprava | Co obnáší |
|---|---|---|
| 3a | **veřejný `by_suffix(step, suffixes)`** | přesun z code-extractoru; patří k `StepsSpec`; export z kořene |
| 3b | **registr zvýraznění**: `register_language(suffix, language)` (+ čtení, výpis), výchozí tabulka `LANGUAGE_BY_SUFFIX` zůstává a rozšiřuje se o `.mjs`, `.cjs` | `render_markdown` se ptá registru; vzor `register_renderer` |
| 3c | **`testing/assert_profile`**: klíč, název výstupu, pravidla na ukázkových cestách (co se vezme / vyřadí), kroky vracejí `str` pro ukázkový text | první `testing/` složka extractoru; pro autory doplňků |
| 3d | rozhodovací bod: **stav „zpracováno jen částečně“** (varování v reportu) a **svazky profilů** | největší změna výsledku a reportu; zítra se rozhodne ano/ne, případně posune |
| 3e | zápis doporučení pro doplňky (jména profilů `code-clean`, `code-no-imports`, `outline`, `src-clean`, `data-all`; jedinečné jméno entry pointu; pravidla `register_all`) | do dokumentace extractoru, text připravím |

Výstup: `extractor` 0.2.0: kód v dávkách, poznámky pro testy a README; nové věci se zapíšou do handoffu pro testy extractoru.

## Krok 4 – Rozdělení kódu

### 4.0 Společný postup

1. **Ty:** z aktuální složky vytvoříš dvě nové struktury a přesuneš soubory podle tabulek níže; mechanické úpravy (importy podle vzorů) uděláš sám.
2. **Ty:** pošleš dva zipy.
3. **Já:** zkontroluji, že se všechny relativní importy trefují do existujících souborů (statická kontrola), zkompiluji, znovu pustím ověření
   (Python oracle přes `ast`, JS oracle přes acorn na ~17 670 souborech, registrace a devět profilů); dodám jen **přepisované soubory a `__init__.py`** jako dávku.
4. **Já:** aktualizuji předávací soubor pro vlákno s testy (nyní pro dvě knihovny).

**Vzory mechanických úprav** (u každého souboru stejná změna; vypíšu je v odpovědi):
- `from ....annotations import Span` (nebo `...`) → `from simplibs.text import Span`
- `from .._helpers import by_suffix` (v souborech profilů) → `from simplibs.extractor import by_suffix`
- `from ...file_rules import ...` zůstává; `from ..AnyParentNameIs import AnyParentNameIs` → `from simplibs.path.rules import AnyParentNameIs`

### 4.1 `simplibs.extractor_python`

| Složka | Přesunout beze změny | Mechanická úprava | Přepíšu já | Smazat / nepřenášet |
|---|---|---|---|---|
| kořen | `py.typed` | | `__init__.py` | |
| `annotations/` | `OnError.py` | | `__init__.py` | `Span.py` |
| `constants/` | `PYTHON_SUFFIXES`, `PYTHON_TEST_DIR_NAMES`, `PYTHON_CONFIG_NAMES` | | `__init__.py` | všechny `JS_*`, `REACT_*`; `VCS/VENV/OUTPUT_DIR_NAMES` podle kontroly 1b |
| `file_rules/` | `atomic/DOT_NAME`, `INIT_NAME`, `MAIN_NAME`; `python/python_base`, `PYTHON_BASE`, `PYTHON_STRICT_EXCLUDE` | | `atomic/IN_DUNDER_DIR`, `VCS_DIRS`, `VENV_DIRS`, `OUTPUT_DIRS`, `atomic/__init__`; `python/PYTHON_TESTS`, `PYTHON_CONFIG`, `python/__init__`, `file_rules/__init__` | `AnyParentNameIs.py`, `_helpers/`, `_validations/`, `atomic/INDEX_NAME`, `UNDERSCORE_NAME`, celá `react/` |
| `logic/` | `python/**` (vše kromě níže) | `python/python_comment_spans.py` (import `Span`) | `logic/__init__.py` | `javascript/` |
| `actions/` | `python/**` | | `actions/__init__.py` | `javascript/` |
| `presets/` | `PYTHON_CLEAN`, `PYTHON_NO_IMPORTS` | | `presets/__init__.py` | `JS_*` |
| `profiles/` | `python/PYTHON_DATA_ALL`, `PYTHON_PROFILES`, `python/__init__` | `python/PYTHON_CODE_CLEAN`, `PYTHON_CODE_NO_IMPORTS`, `PYTHON_OUTLINE`, `PYTHON_SRC_CLEAN` (import `by_suffix`) | `profiles/__init__.py` | `_helpers/`, `PROFILES.py`, `react/` |
| `plugin/` | `__init__.py` | `register_all.py` (`PROFILES` → `PYTHON_PROFILES`) | | |

### 4.2 `simplibs.extractor_javascript`

| Složka | Přesunout beze změny | Mechanická úprava | Přepíšu já | Smazat / nepřenášet |
|---|---|---|---|---|
| kořen | `py.typed` | | `__init__.py` | |
| `annotations/` | – | | – (složka není potřeba, `Span` se bere z `text`) | celá |
| `constants/` | `JS_SUFFIXES`, `JS_REGEX_KEYWORDS`, `JS_SEPARATORS`, `JS_CLOSING_TAG`, `JS_IMPORT_PATTERN`, `JS_REQUIRE_PATTERN`, `JS_EXPORT_LIST_PATTERN`, `JS_EXPORT_DEFAULT_NAME_PATTERN`, `JS_EXPORT_KEYWORD_PATTERN` | | `JS_TEST_DIR_NAMES`, `JS_CONFIG_NAMES`, `JS_ASSET_DIR_NAMES` (přejmenované `REACT_*`), `__init__.py` | všechny `PYTHON_*`, `REACT_*`, `VENV_DIR_NAMES`; `VCS/OUTPUT_DIR_NAMES` podle 1b |
| `file_rules/` | `atomic/DOT_NAME`, `INDEX_NAME`, `UNDERSCORE_NAME` | | `atomic/VCS_DIRS`, `OUTPUT_DIRS`, `atomic/__init__`; nová `javascript/` (`JS_FILES`, `js_base`, `JS_BASE`, `JS_TESTS`, `JS_CONFIG`, `JS_ASSET_DIRS`, `JS_STRICT_EXCLUDE`, `__init__`); `file_rules/__init__` | `AnyParentNameIs.py`, `_helpers/`, `_validations/`, `atomic/INIT_NAME`, `MAIN_NAME`, `IN_DUNDER_DIR`, `VENV_DIRS`, celé `python/` a `react/` |
| `logic/` | `javascript/**` (vše kromě níže) | `javascript/_helpers/JsScan.py`, `scan_js.py`, `remove_with_gaps.py` a `javascript/js_comment_spans.py` (import `Span`) | `logic/__init__.py` | `python/` |
| `actions/` | `javascript/**` | | `actions/__init__.py` | `python/` |
| `presets/` | `JS_CLEAN`, `JS_NO_IMPORTS` | | `presets/__init__.py` | `PYTHON_*` |
| `profiles/` | – | | všechny nové: `JS_CODE_CLEAN`, `JS_CODE_NO_IMPORTS`, `JS_DATA_ALL`, `JS_SRC_CLEAN`, `JS_PROFILES`, `__init__` (systém `javascript`, výstupy `javascript_code_clean.md` atd.) | `_helpers/`, `PROFILES.py`, `python/`, `react/` |
| `plugin/` | `__init__.py` | | `register_all.py` | |

Rozsah: přepisuji zhruba 12 souborů v Pythonu a 25 v JavaScriptu (většinou malé); přesouvá se kolem 90 souborů, z nichž jen asi 8 potřebuje úpravu importu.

### 4.3 Co je nutné po rozdělení nastavit (do dokumentačního vlákna, ale rozhodnuté zde)

- `pyproject.toml` obou knihoven: závislosti (`simplibs-extractor>=0.2.0`, `simplibs-text`, `simplibs-path`, `simplibs-rules`, `simplibs-actions`, `simplibs-validate`, `simplibs-exception`); entry pointy:
  `python = "simplibs.extractor_python:register_all"`, `javascript = "simplibs.extractor_javascript:register_all"` ve skupině `simplibs.extractor.plugins`.
- `tests.yml`: Python knihovna bez Node; JavaScript knihovna s Node pro oracle testy (`acorn` jako vývojová závislost, testy `skipif` bez Node).
- Staré `03-02__CODE_EXTRACTOR` se po úspěšném rozdělení odloží (nebylo nikdy vydáno).

## Krok 5 – Uzavření

1. Aktualizovaný `HANDOFF_code_extractor_tests.md` (nyní pro **dvě** knihovny a upravený extractor, `path`, `text`).
2. Seznam následných vláken (každé samostatné): testy `path` a `text` pro nové věci, testy extractoru 0.2.0 (jestli už nejsou rozpracované),
   testy `extractor-python`, testy `extractor-javascript`, potom dokumentace (v tomto pořadí a po jednom).
3. Zápis dohodnutých „konvencí doplňků“ (3e) pro dokumentaci extractoru.

## Rizika, na která se dá dávat pozor

| Riziko | Jak se zmírní |
|---|---|
| Rozpracované testy extractoru se rozejdou s jeho úpravami | kontrola 1e; nové věci se zapíšou do jeho handoffu |
| Ručně přesunuté soubory mají jiné relativní importy | statická kontrola importů ve kroku 4.0 (bod 3) |
| `IsIn` nebo `IGNORE_*` nejsou přesně to, co potřebujeme | kontroly 1a, 1b jsou před jakýmkoli psaním; jinak zůstane `one_of` a naše konstanty |
| Při přejmenování `react` → `javascript` se něco přehlédne | vše je přepsané celé; po přepsání proběhne celé ověření (oracle + devět profilů) |
| Dvě knihovny = dvojí správa | druhá vzniká podle první; stejné skeleton, stejné šablony |

## Odhad rozsahu (pro rozložení kreditů, ne časový slib)

Krok 0: malý. Krok 1: malý (čtení). Krok 2: malý až střední (3 malé úpravy). Krok 3: střední (3a až 3c; 3d podle rozhodnutí).
Krok 4: střední (hlavní práci uděláš ty přesunem; já přepisy a kontrolu). Krok 5: malý.
Navrhuji nezačínat další krok, dokud předchozí nemá svůj výstup, a mezi kroky 3 a 4 případně udělat přestávku.
