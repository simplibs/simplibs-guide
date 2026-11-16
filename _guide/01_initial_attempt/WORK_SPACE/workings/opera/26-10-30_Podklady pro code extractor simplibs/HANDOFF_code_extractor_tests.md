# HANDOFF – simplibs-code-extractor: kód hotový, další je vlákno s TESTY (verze 3.0)

> Pro Claude v novém vlákně (testy `simplibs-code-extractor`). Čti spolu s `HANDOFF_extractor.md` (v1.2) a
> `HANDOFF_dodatek_v2_code_extractor.md`. **Kde se liší, platí tento soubor a README vydaných knihoven.**
> Uživatel píše česky, kód a identifikátory jsou anglicky. Tohle vlákno dělá JEN testy (dokumentace je další vlákno).
> Uživatel preferuje klidný, navrhující tón, jednu věc po druhé a soubory ve formátu `# >>> relativní/cesta`
> (jeho skript je rozdělí); opravy posílat jako celé soubory pod stejnou značkou; žádná TODO v kódu;
> vše pro jiná vlákna napsat do chatu.

## 1. Stav

- **Kód je hotový** (6 várek, 130 souborů, adresář `LIBS/03-02__CODE_EXTRACTOR/simplibs-code-extractor/`).
  Vlákno s kódem ho ověřovalo, ale **s pravými knihovnami `simplibs` se nikdy nespustil** (v tom prostředí nebyly
  nainstalované): stály za nimi zástupné třídy, jen `remove_spans` z `simplibs-text` byla skutečná kopie.
- Rozhodnutí z draftu (všech 10 otázek) potvrdil uživatel podle mých návrhů; viz §4.
- `testing/` složka v knihovně **není** (nic, co by uživatel definoval): kroky jsou obyčejné `Action`, na ty stačí `assert_action`.
- Oprava extractoru 0.1.1 (skripty volají `load_plugins()`) už je ve zdrojích `extract_here` i `generate_local_script`.
- `simplibs-text` je vydaný (obsahuje `remove_spans`, `compact`, `cleanup_whitespace`, presety `CLEANUP_WHITESPACE`, `COMPACT`).

## 2. Co se při prvním spuštění nemuselo potvrdit (ověřit jako první)

| Místo | Předpoklad |
|---|---|
| `from simplibs.rules import Rule, Equals, StartsWith, EndsWith, Regex` | tyto názvy jsou v kořeni `simplibs.rules` |
| `from simplibs.path.rules import NameIs, HasSuffix` | `HasSuffix(*suffixes)` bere víc přípon, ignoruje velikost písmen |
| `from simplibs.exception import ParamError, ValidationError` | `ValidationError` přijímá `context=`; karty přijímají `exception=` |
| `from simplibs.actions import create_action, Action` | `Action` je veřejný (jen typová nápověda v `profiles/_helpers/by_suffix.py`) |
| `Action >> hotový řetěz` | `RemovePythonComments() >> RemovePythonDocstrings() >> CLEANUP_WHITESPACE` funguje |
| `simplibs.extractor`: `Profile`, `register_profile` | `register_profile` vrací `Profile`; `Profile.key` je `"system/name"` |

## 3. Struktura balíčku (po všech várkách)

Vrstvy se dívají jen doleva: `annotations ← constants ← file_rules ← logic ← actions ← presets ← profiles ← plugin`.

```
├── actions/
│   ├── javascript/
│   │   ├── RemoveJsImports.py
│   │   ├── RemoveJsRequires.py
│   │   ├── StripJsComments.py
│   │   ├── StripJsExports.py
│   │   └── __init__.py
│   ├── python/
│   │   ├── PythonOutline.py
│   │   ├── RemovePythonComments.py
│   │   ├── RemovePythonDecorators.py
│   │   ├── RemovePythonDocstrings.py
│   │   ├── RemovePythonImports.py
│   │   └── __init__.py
│   └── __init__.py
├── annotations/
│   ├── OnError.py
│   ├── Span.py
│   └── __init__.py
├── constants/
│   ├── JS_CLOSING_TAG.py
│   ├── JS_EXPORT_DEFAULT_NAME_PATTERN.py
│   ├── JS_EXPORT_KEYWORD_PATTERN.py
│   ├── JS_EXPORT_LIST_PATTERN.py
│   ├── JS_IMPORT_PATTERN.py
│   ├── JS_REGEX_KEYWORDS.py
│   ├── JS_REQUIRE_PATTERN.py
│   ├── JS_SEPARATORS.py
│   ├── JS_SUFFIXES.py
│   ├── OUTPUT_DIR_NAMES.py
│   ├── PYTHON_CONFIG_NAMES.py
│   ├── PYTHON_SUFFIXES.py
│   ├── PYTHON_TEST_DIR_NAMES.py
│   ├── REACT_ASSET_DIR_NAMES.py
│   ├── REACT_CONFIG_NAMES.py
│   ├── REACT_TEST_DIR_NAMES.py
│   ├── VCS_DIR_NAMES.py
│   ├── VENV_DIR_NAMES.py
│   └── __init__.py
├── file_rules/
│   ├── _helpers/
│   │   ├── __init__.py
│   │   └── one_of.py
│   ├── _validations/
│   │   ├── __init__.py
│   │   ├── raise_invalid_operand_error.py
│   │   └── raise_no_values_error.py
│   ├── atomic/
│   │   ├── DOT_NAME.py
│   │   ├── INDEX_NAME.py
│   │   ├── INIT_NAME.py
│   │   ├── IN_DUNDER_DIR.py
│   │   ├── MAIN_NAME.py
│   │   ├── OUTPUT_DIRS.py
│   │   ├── UNDERSCORE_NAME.py
│   │   ├── VCS_DIRS.py
│   │   ├── VENV_DIRS.py
│   │   └── __init__.py
│   ├── python/
│   │   ├── PYTHON_BASE.py
│   │   ├── PYTHON_CONFIG.py
│   │   ├── PYTHON_STRICT_EXCLUDE.py
│   │   ├── PYTHON_TESTS.py
│   │   ├── __init__.py
│   │   └── python_base.py
│   ├── react/
│   │   ├── REACT_ASSET_DIRS.py
│   │   ├── REACT_BASE.py
│   │   ├── REACT_CONFIG.py
│   │   ├── REACT_FILES.py
│   │   ├── REACT_STRICT_EXCLUDE.py
│   │   ├── REACT_TESTS.py
│   │   ├── __init__.py
│   │   └── react_base.py
│   ├── AnyParentNameIs.py
│   └── __init__.py
├── logic/
│   ├── javascript/
│   │   ├── _helpers/
│   │   │   ├── JsScan.py
│   │   │   ├── __init__.py
│   │   │   ├── find_matches_outside.py
│   │   │   ├── is_word_char.py
│   │   │   ├── regex_allowed.py
│   │   │   ├── remove_with_gaps.py
│   │   │   ├── scan_js.py
│   │   │   ├── skip_regex.py
│   │   │   ├── skip_string.py
│   │   │   └── skip_template.py
│   │   ├── __init__.py
│   │   ├── js_comment_spans.py
│   │   ├── remove_js_imports.py
│   │   ├── remove_js_requires.py
│   │   ├── strip_js_comments.py
│   │   └── strip_js_exports.py
│   ├── python/
│   │   ├── _helpers/
│   │   │   ├── SourceOffsets.py
│   │   │   ├── __init__.py
│   │   │   ├── collect_definitions.py
│   │   │   ├── cut_statements.py
│   │   │   ├── describe_source_failure.py
│   │   │   ├── find_decorator_spans.py
│   │   │   ├── find_docstrings.py
│   │   │   ├── find_imports.py
│   │   │   ├── first_doc_line.py
│   │   │   ├── format_type_params.py
│   │   │   ├── guarded_parse.py
│   │   │   ├── outline_node.py
│   │   │   └── parse_python.py
│   │   ├── _validations/
│   │   │   ├── __init__.py
│   │   │   └── raise_python_source_error.py
│   │   ├── __init__.py
│   │   ├── python_comment_spans.py
│   │   ├── python_outline.py
│   │   ├── remove_python_comments.py
│   │   ├── remove_python_decorators.py
│   │   ├── remove_python_docstrings.py
│   │   └── remove_python_imports.py
│   └── __init__.py
├── plugin/
│   ├── __init__.py
│   └── register_all.py
├── presets/
│   ├── JS_CLEAN.py
│   ├── JS_NO_IMPORTS.py
│   ├── PYTHON_CLEAN.py
│   ├── PYTHON_NO_IMPORTS.py
│   └── __init__.py
├── profiles/
│   ├── _helpers/
│   │   ├── __init__.py
│   │   └── by_suffix.py
│   ├── python/
│   │   ├── PYTHON_CODE_CLEAN.py
│   │   ├── PYTHON_CODE_NO_IMPORTS.py
│   │   ├── PYTHON_DATA_ALL.py
│   │   ├── PYTHON_OUTLINE.py
│   │   ├── PYTHON_PROFILES.py
│   │   ├── PYTHON_SRC_CLEAN.py
│   │   └── __init__.py
│   ├── react/
│   │   ├── REACT_CODE_CLEAN.py
│   │   ├── REACT_CODE_NO_IMPORTS.py
│   │   ├── REACT_DATA_ALL.py
│   │   ├── REACT_PROFILES.py
│   │   ├── REACT_SRC_CLEAN.py
│   │   └── __init__.py
│   ├── PROFILES.py
│   └── __init__.py
├── __init__.py
└── py.typed
```

## 4. Rozhodnutá chování (testy je mají hlídat)

- **Soubory**: `python_base(include_init=True, include_main=True)`, `react_base(include_index=True, include_underscore=True)`.
  Dunder soubory jako `__version__.py` se berou; dunder složky (`__pycache__`) ne.
- **Pravidla se vyhodnocují na cestě relativní ke zdroji** (projekt uložený v `tests/proj` se nevyřadí).
- **`on_error`** u Pythonu: `"raise"` (výchozí, karta `CODE_EXTRACTOR_PYTHON_SOURCE_INVALID`, soubor je v extractoru `error`)
  nebo `"keep"` (text beze změny). Profily běží s `raise`. JS kroky `on_error` nemají (skener nikdy neselže).
- **Text s `\r`** Python kroky odmítnou (karta), extractor ho nepředává.
- **Profily**: `python/{code-clean, code-no-imports, data-all, outline, src-clean}`, `react/{code-clean, code-no-imports, data-all, src-clean}`;
  výstupy `python_code_clean.md` atd. `code-clean`/`src-clean` končí `CLEANUP_WHITESPACE`, `code-no-imports` `COMPACT`.
- **Komentáře Python**: `tokenize`, vč. mezer před komentářem; shebang a coding řádek se odstraňují.
- **Docstring** = první příkaz modulu/třídy/funkce; prázdné tělo (mimo modul) dostane `pass`; `def f(): """d"""` → `def f(): pass`.
- **Import step**: na jakékoli hloubce; `import a; x = 1` → `x = 1`; `x = 1; import a` → `x = 1`.
- **Outline**: třídy a funkce modulu + členy tříd, i pod `if/try/with`; funkce ve funkci se nevypisují; výstup vždy platný Python;
  komentář `# první řádek docstringu`; `class Box[T]` jen na 3.12+. S `on_error="keep"` vrací CELÝ původní soubor.
- **JS**: skener (ne parser) zná řetězce, šablony (`${}` s regexem uvnitř), regexy; `//` po `:` není komentář (`http://` v JSX textu);
  blokový komentář mezi dvěma tokeny nechá mezeru (`a/**/b` → `a b`); `{/* c */}` → `{}`.
- **JS příkazy** (`remove_js_imports/requires`, `strip_js_exports`) se hledají řádkovými vzory a jen tam, kde shoda začíná v kódu
  (ne v řetězci, šabloně, komentáři). Příkaz, který pokračuje na dalším řádku, se nebere (`var a = require("a")` + `, b = …`,
  `export default X` + `? a : b`); `;` na dalším řádku patří k příkazu.

## 5. Jak byl kód ověřen (použít jako vzor testů)

- **Python**: oracle přes `ast` na všech platných `.py` ze standardní knihovny 3.12 (574 souborů, 0 chyb):
  `ast.dump(po odstranění komentářů) == ast.dump(původní)`; po docstringech = původní strom bez docstringů (a `Pass`);
  po importech/dekorátorech obdobně; kostra `python_outline` (druh, jméno, hloubka) = kostra z původního stromu.
  Vše idempotentní. **Python 3.11 nezkoušen** (tokenizace f-stringů se liší) – CI na 3.11 a 3.12 a 3.13.
- **JavaScript**: oracle přes `acorn` (v Node 22: `node --expose-internals`, `require('internal/deps/acorn/acorn/dist/acorn')`) na ~17 670 souborech:
  komentáře 17 670/17 670 shodné stromy; řetěz komentáře → importy → requires → exporty proti referenčnímu stromu: 17 668 shodných, 0 nepřeložitelných,
  2 rozdíly jen v „leading semicolon“ stylu (`;('use strict')`). Referenční transformace: odeber `ImportDeclaration`, require-deklaraci
  (jeden deklarátor, `Identifier|ObjectPattern|ArrayPattern`, `require("řetězec")` volitelně `.člen`), `Export*` bez deklarace a `export default Identifier`;
  `export` před deklarací nahraď deklarací; vždy jen pokud je příkaz sám na svých řádcích (kontrola na textu po odstranění komentářů).
  V testech repozitáře nahradit balíčkem `acorn` z npm a testy označit `skipif`, pokud chybí Node.
- **Ruční případy** (každý = jeden test), Python: jednořádkové `def f(): """d"""`, `class A: "x"`, středníky na obou stranách,
  `("""doc""")` v závorce, `é`/`€` před uzlem (bajtové sloupce), vnořené funkce, f-string, který není docstring, řetězec s `#`,
  `@(lambda f: f)`, víceřádkový `@app.route(...)`, `@a @ b`, `print "a"  # c` (tokenizovatelné, ne parsovatelné),
  `on_error="keep"` pro `x = (`, špatné odsazení, neukončený řetězec, `\r`, nulový bajt.
  JS: `"http://x"`, regex `/[/*]/`, šablona s `${ "/* x */" }`, `${ s.replace(/'|"/g, "") }`, `a/**/b`, `<T,>(x: T) =>`, JSX `</div>`,
  `0</image\/x/.test(p)` (regex po `<`), apostrof v JSX textu, JSDoc, neukončený `/*`, prázdný vstup; importy: víceřádkový,
  `import { "main" as m } from`, `import type`, dynamický `import("m")` zůstává, import v šabloně a v blokovém komentáři zůstává;
  requires: comma-first, `;` na dalším řádku, dvojité vnoření destrukturování, `require(name)` zůstává; exporty: `export default cond ? a : b`,
  anonymní `export default function () {}` zůstává, `export interface/type/enum/declare`.
- **Soubory/pravidla**: `PYTHON_BASE`, `PYTHON_STRICT_EXCLUDE`, `REACT_BASE`, `REACT_STRICT_EXCLUDE`, `python_base`/`react_base` přepínače
  (cesty v kódu verifikace: `latest_data.py`, `contest.py`, `attest.py` NEJSOU testy; `tests.py`, `conftest.py`, `src/App.test.tsx`, `latest.js` …),
  `AnyParentNameIs` (soubor v kořeni, absolutní cesta, `None`, číslo, prázdný řetězec, funkce, která vyhodí chybu, rozbitý operand).

## 6. Co přidat v testech navíc

- Integrační: `extract()` nad malým ukázkovým projektem (`pkg/`, `tests/`, `node_modules/`, `src/App.tsx`) pro každý z devíti profilů;
  výstup bez komentářů a importů; `src-clean` vynechá testy a konfiguraci.
- `load_plugins()` s podvrženým entry pointem: `register_all` se načte, `list_profiles("python")` obsahuje pět profilů; `register_all()` dvakrát = stejné klíče.
- `extract_here(__file__, profile="python/code-clean")` v dočasné složce (skript sám najde add-on přes `load_plugins`).
- Karty: `assert_exception_function` ze `simplibs.exception.testing` pro `raise_python_source_error`, `raise_invalid_operand_error`, `raise_no_values_error`
  a pro `AnyParentNameIs.build_exception` (typ `ValidationError`, `TypeError` pro ne-cestu, `ValueError` jinak).
- Konstanty: každý z `JS_*_PATTERN` na vlastních případech (viz §5).
- Testy zrcadlí strukturu balíčku (`tests/.../_validations/test_raise_*_error.py`).

## 7. Známá omezení (patří do testů jako „dokumentované chování“, ne jako chyby)

- `compact`/`COMPACT` maže prázdné řádky i uvnitř víceřádkových řetězců; `CLEANUP_WHITESPACE` je zkracuje na jeden. Ochrana literálů je až 0.2.
- Anotace typů (`TypeAnnotations` ze starého kódu) se neodstraňují; těla funkcí/tříd se nevyřezávají (jen `outline`).
- `import a  # note` bez předchozího odstranění komentářů nechá `  # note`.
- Víc příkazů na jednom řádku (minifikované soubory) JS kroky nemění.
- Komentář s novým řádkem mezi dvěma tokeny na jednom řádku (`return /* \n */ x`) mění pravidla pro ASI.
- `.mjs`/`.cjs` nejsou v `LANGUAGE_BY_SUFFIX` extractoru (jen kosmetika zvýraznění v Markdownu).

## 8. Co nahrát do vlákna s testy

`HANDOFF_code_extractor_tests.md` (tento soubor), `HANDOFF_extractor.md`, zip nebo rozbalený `src/` knihovny `code-extractor`,
README a zdroj ukázkových testů z `simplibs-extractor` (jedna `_validations` a jedna `logic` test + `conftest.py`),
README `simplibs-exception/docs/testing/` (`assert_exception_function`) a `simplibs-actions/docs/README_TESTING_ASSERT_ACTION.md`.

## 9. Protokol aktualizace

Na konci vlákna s testy vytvořit verzi 4.0 tohoto souboru (stav testů, nalezené chyby kódu a jejich opravy jako celé soubory),
a poté předat do vlákna s dokumentací (README hlavní + `docs/README_CODE_EXTRACTOR_<SLOŽKA>.md`, `CHANGELOG.md`, `pyproject.toml`
s entry pointem `code = "simplibs.code_extractor:register_all"` a závislostmi `simplibs-actions`, `-exception`, `-extractor`, `-path`, `-rules`, `-text`, `-validate`).
