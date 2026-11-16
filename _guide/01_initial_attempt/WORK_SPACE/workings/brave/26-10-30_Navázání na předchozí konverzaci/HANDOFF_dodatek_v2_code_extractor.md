# HANDOFF – dodatek v2: stav po vydání simplibs-extractor 0.1.0

> Pro Claude v novém vlákně (práce na `simplibs-code-extractor`). Čti spolu s `HANDOFF_extractor.md` (v1.2),
> `PLAN_extractor_roadmap.md` a třemi `DRAFT_*.md`. **Kde se tento dodatek liší od draftů, platí dodatek a README
> vydaných knihoven.** Uživatel píše česky, kód a identifikátory jsou anglicky.
> Co je `[POTVRDIT]`, nebylo v tomto vlákně vidět; neber to jako fakt.

## 1. Stav

- `simplibs-extractor` **0.1.0 je vydán** (GitHub + PyPI). T4–T8 plánu jsou hotové. Draft extraktoru z v1.1
  vznikal proti zástupným knihovnám; skutečné API je v README extractoru (ta jsou autoritativní).
- `simplibs-text` (T3): **[POTVRDIT]** zda je hotový a vydaný, a zda obsahuje `apply_spans` a `compact`.
  Vydaný extractor na `text` závislý **není** (v jeho závislostech chybí); kroky profilu jsou obecné `Action`.
- `code-extractor` (T10) je další na řadě. Draft (`DRAFT_code_extractor_library.md`) je ověřený na procesorech
  (Python AST/tokenize, JS skener), ale ne proti skutečným knihovnám.

## 2. Skutečné API extractoru, na které se code-extractor napojuje

- `Profile(system, name, description="", include=None, exclude=None, steps=None, output_name="extraction.md",
  format="markdown")`, frozen, validováno `@validate_dataclass`. `key` = `"system/name"`. `system` a `name` jsou
  neprázdné bez `/`, `,` a mezer. `output_name` je přenosné jméno souboru.
- `steps` je `StepsSpec`: `None`, jedna `Action`, nebo mapa `přípona -> Action` (klíče malými písmeny, `".py"`,
  nebo `"*"` jako záložní). **Mapa přípona → akce je právě to, co potřebuje systém `react` (.js/.jsx/.ts/.tsx).**
- `register_profile(profile, *, replace_existing=False)`; `get_profile(key)`; `list_profiles(system=None)`.
- **Pravidla `include`/`exclude` se vyhodnocují na cestě relativní ke zdroji.** Config pravidla jen zužuje:
  `include` se s profilem skládá AND, `exclude` OR. Pravidla jsou jeden `Rule`, skládá se `&`, `|`, `~`.
- Výchozí ignorování `.git`, `__pycache__`, `node_modules`, venv… zajišťuje `simplibs-path` (`DEFAULT_IGNORE_NAMES`).
- Krok profilu musí vracet `str`, jinak karta `EXTRACTOR_STEP_RESULT_INVALID`. **Výjimka v kroku označí jen ten
  soubor jako `error`** (`transform failed: …`) a běh pokračuje, ale je neúspěšný. Stavy souboru: `ok`, `skipped`, `error`.
- **Plugin:** entry-point skupina `simplibs.extractor.plugins`, hodnota `module:function`. Funkce bez argumentů,
  registruje s `replace_existing=True`, je rychlá a tichá, používá jen veřejné API. `load_plugins()` vrací
  `(loaded, failed)`; chybný plugin nezastaví ostatní.
- Výstup nese `GENERATED_MARKER`. Fence jazyk z `LANGUAGE_BY_SUFFIX` (`.mjs` a `.cjs` v něm **nejsou**; použije se
  přípona bez tečky, tedy `mjs`/`cjs`, bez zvýraznění).
- Veřejný kořen `simplibs.extractor`: `extract`, `extract_many`, `extract_here`, `generate_local_script`,
  `register_profile`, `get_profile`, `list_profiles`, `list_systems`, `expand_profile_keys`, `register_renderer`,
  `get_renderer`, `list_formats`, `load_plugins`, `Entry`, `ExtractionConfig`, `ExtractionResult`, `FileReport`,
  `Profile`, `RenderContext`, `estimate_tokens`, `format_summary`, `FileStatus`, `OutputFormat`, `OverwritePolicy`,
  `StepsSpec`, `DEFAULT_PROFILE_KEY`, `GENERATED_MARKER`.

## 3. Rozdíly: draft → skutečnost

| Draft říká | Skutečnost | Důsledek pro T10 |
|---|---|---|
| `exceptions/` s `PythonSourceError(ValueError)` | Knihovny nemají vlastní třídy výjimek. Chyba je karta ze `simplibs-exception`, vyhazovaná funkcí `raise_*_error` v soukromé složce `_validations/` u konzumenta; název chyby s prefixem (`EXTRACTOR_*`, tady např. `CODE_EXTRACTOR_*`) | přepsat `PythonSourceError` na kartu + `_validations/` |
| balíček `annotations/ exceptions/ file_rules/ languages/ profiles/ plugin.py testing/` | zavedené konvence: soukromé složky `_validations/`, `_helpers/`, `_common/`; `constants/` v kořeni; `__all__` jen tam, kde se deklaruje druhá veřejná úroveň; testy zrcadlí strukturu | rozvržení balíčku rozhodnout znovu podle konvencí (viz §4) |
| `chain(a, b, c)` | `a >> b >> c` z `simplibs-actions`; `@to_action` pro funkce | parametrizované procesory (`on_error`, `include_init`) ověřit v README `actions` |
| `compact`/`apply_spans` z `simplibs-text` | vydaný extractor `text` nepoužívá | `[POTVRDIT]` obsah vydaného `text`; jinak `apply_spans` zatím do `languages/common` |
| `AnyParentNameIs` v `simplibs-path` `[OVĚŘIT]` | `[POTVRDIT]` v README `path`; jinak vlastní `Rule` v `file_rules/atomic` | |
| `on_error="keep"`: nevalidní soubor se vrátí beze změny, bez varování | extractor nemá stav „ok, ale nezpracováno“; výjimka v kroku = soubor `error` | rozhodnout: `keep` (tichý) vs. `raise` (soubor `error` s důvodem) vs. nová funkce extractoru |
| `register_all` | musí splnit pravidla pluginu z §2 (bez argumentů, `replace_existing=True`, tiché) | |

## 4. Konvence zavedené při dokončení extractoru (dodržet)

- **Vrstvy se dívají jen doleva.** Extractor: `annotations ← constants ← definitions ← registry ← logic ← plugins ← scripts ← cli`.
- **Soukromé složky:** `_validations/` (funkce, které vyhazují karty; jedna funkce = jedna situace), `_helpers/`,
  `_common/`. Konzument je importuje relativně (`from ._validations import …`). Každá složka má `__init__.py`
  s importy a `_DESIGN_NOTES` (tabulka součástí).
- **Funkce:** jeden soubor = jedna funkce/třída; v souboru funkce + `_DESIGN_NOTES`; kroky v těle číslované
  komentáři `# 1.`, `# 2.`; docstring Google styl (Args/Returns/Raises). Veřejné funkce `@validate_call`.
- **Chyby:** karta (`ParamError`, `NotFoundError`, `StateError`, …) s `error_name`, `label`, `value`, `problem`,
  `expected`, `how_to_fix`, `exception=`. Testují se `assert_exception_function` ze `simplibs.exception.testing`.
- **Testy** zrcadlí strukturu balíčku (`tests/.../_validations/test_raise_*_error.py`).
- **README:** hlavní README + `docs/README_<KNIHOVNA>_<SLOŽKA>.md`; každá funkce má Parameters / Returns /
  Raises / Example usage / „Under the hood“. `CHANGELOG.md` ve formátu Keep a Changelog.
- Privátní funkce výjimek nejsou součástí rozhraní; veřejná je karta (třída + `EXTRACTOR_*` název).

## 5. Otevřené věci k rozhodnutí v T10 (podle priority)

1. **Skripty nenačítají pluginy (ověřeno ve zdrojích extractoru 0.1.0).** `load_plugins()` volá jen
   `cli/run_cli.py`. `extract_here()` i `generate_local_script()` hned na začátku volají `resolve_profile(profile)`
   → `get_profile(key)` nad prázdným registrem, takže vygenerovaný skript
   `extract_here(__file__, profile='python/code-clean')` selže s `EXTRACTOR_PROFILE_NOT_FOUND`, i když je
   `code-extractor` nainstalovaný; stejně tak `generate_local_script(..., profile="python/code-clean")` a podpříkaz
   `init` vyrobí skript, který pak nejde spustit. Dokumentace skriptů přitom slibuje, že skript funguje tam, kde je
   add-on nainstalovaný. (Pro čisté volání `extract()` z Pythonu je to zdokumentované: add-ony se načítají explicitně
   `load_plugins()`.)
   **Řešení (nejčistší, v souladu s vrstvami):** `extract_here` a `generate_local_script` (vrstva `scripts`, která leží
   až za `plugins`) zavolají `load_plugins()` před `resolve_profile`, jen když je `profile` řetězec. Změna do
   `logic/select/resolve_profile` **nejde**, protože `logic` leží před `plugins` a vrstvy se dívají jen doleva.
   Je to opravná verze **0.1.1** (kód, test s podvrženým registrem, README `SCRIPTS`, `CHANGELOG`). Vývoj
   code-extractoru tím blokovaný není (testy volají `register_all()` / `load_plugins()` přímo), blokované je až
   **vydání** code-extractoru.
2. Co dělat s nevalidním zdrojem (`on_error`), viz §3.
3. `simplibs-text`: kde bude `apply_spans` (a `compact`, který maže prázdné řádky i uvnitř víceřádkových řetězců).
4. `AnyParentNameIs`: je v `simplibs-path`, nebo vlastní `Rule`.
5. **Python 3.11 vs 3.12.** Projekt podporuje 3.11+, draft se ověřoval na 3.12. Tokenizace f-stringů se liší
   (od 3.12 `FSTRING_START/MIDDLE/END`), a `python_comment_spans` stojí na `tokenize`. Nutné otestovat obě verze.
6. `.mjs`/`.cjs` v `LANGUAGE_BY_SUFFIX` extractoru (drobnost: zvýraznění v Markdownu).
7. Rozvržení balíčku podle konvencí z §4 (a jak pojmenovat chybové názvy).

## 6. Doporučený postup vláken

- **T10a:** `file_rules`, profily, plugin, registrace; testy proti skutečnému extractoru (`extract()` nad ukázkovým projektem).
- **T10b:** Python procesory (komentáře, docstringy, importy, dekorátory, `python_outline`) + oracle testy přes `ast`.
- **T10c:** JS skener a procesory (komentáře, importy, `require`, `export`) + oracle testy (volitelně `acorn`/`typescript`).
- Oprava z bodu 1 §5 (extractor 0.1.1) se dělá v samostatném krátkém vláknu a musí vyjít před vydáním code-extractoru; T10a na ní nečeká.
- Na konci každého vlákna aktualizovat handoff (protokol v §10 handoffu v1.2).
