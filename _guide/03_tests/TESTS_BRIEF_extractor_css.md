# Brief: tests of `simplibs-extractor-css`

(Filled in by the AI from the code, the way the guide expects the author to fill it in; the author only confirms.)

## 1. The library

| | |
|---|---|
| Package | `simplibs-extractor-css` (import `simplibs.extractor_css`) |
| Version | 0.1.0 |
| One line | The CSS add-on of `simplibs-extractor`: file rules for CSS, SCSS and Less, steps that remove comments and imports, an outline step, five ready profiles |
| README | not written yet |
| Code | `src/` attached as `extractor_css.zip` (72 `.py` files, 61 without `__init__.py`) |
| `requires-python` | 3.11 |

## 2. What to do

- [x] **New suite**: the library has no tests yet.

## 3. Kinds of code

| Folder / files | Kind | Tool |
|---|---|---|
| `constants/` (13 files) | 4 compiled patterns, 9 tuples / strings / a dict | plain `pytest` |
| `file_rules/atomic/`, `file_rules/css/` (8) | rule **instances** built from rule classes of `simplibs-path` and operators (`&`, `~`, `|`) | plain `pytest` (behavior table); no contract tool, see below |
| `logic/` (4 public functions) | strict text functions with `@validate_call`, warnings on damaged input | plain `pytest` |
| `logic/_helpers/` (19) | small pure functions, one scanner, two small classes (`CssScan`, `Protected`) | plain `pytest` |
| `actions/` (3) | `create_action` actions over the public functions | `assert_action` |
| `presets/` (6) | pipeline chains, ready instances | `assert_action` with `deep_check=False` |
| `profiles/` (5 + `CSS_PROFILES` + `steps_for_css`) | `Profile` objects | `assert_profile` |
| `plugin/register_all.py` | registers into the registries of the extractor | plain `pytest` with an isolating fixture |
| root | `__all__`, layer layout | `test_public_api.py`, `test_architecture.py` |

## 4. Things the tests must know

- **Global state:** the language and profile registries of `simplibs-extractor` (changed by `register_all`).
- **Platform-dependent code:** none.
- **Dependencies' testing tools used here:** `assert_action` (`simplibs-actions`), `assert_profile` (`simplibs-extractor`).
- **Documented surprises to pin down:** `//` is code in plain `.css`; a comment between two name characters leaves one space; a damaged file comes back unchanged with a warning; `.sass` is left out; `static` is not an output folder; the base rule leaves out only dot *files*.
- **Threads, async, context variables:** no.
- **Files and folders the library touches:** none (path rules are lexical).

## 5. Out of scope and decisions

- **Not to be tested:** nothing.
- **Deviations from the guide:** see the report of the pilot.
- **Delivery:** one batch (66 files, with `pyproject.toml` and `tests.yml`).
