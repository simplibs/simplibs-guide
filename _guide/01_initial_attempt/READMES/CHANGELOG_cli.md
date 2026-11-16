# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [0.1.0] - 2026-10-24

### ✨ Added

#### Prompts

* `prompt_text(message, *, default, allow_empty, rule, invalid_message)` — a line of text, optionally judged by a `Rule` or any `(str) -> bool` callable; the default goes through the rule like an answer
* `prompt_int(message, *, default, minimum, maximum)` — a whole number within optional limits; one sentence ("Please enter a whole number from 1 to 64.") answers every refusal
* `prompt_secret(message, *, allow_empty)` — a line typed without being shown (`getpass`); whitespace is kept
* `prompt_confirm(message, *, default)` — a yes/no question with a `[Y/n]` hint that follows the default; always returns a `bool`
* `prompt_choice(message, options, *, default)` — one key from a described set, printed as an aligned list; the result is always one of the keys
* `prompt_multi_choice(message, options, *, default, allow_empty)` — one or more comma-separated keys, in the order typed, without repeats; returns a tuple
* `prompt_path(message, *, kind, must_exist, create_if_missing, default, rule, invalid_message)` — a normalized `Path` (`~` expanded, made absolute, pasted quotes removed) of a given kind, existing or created, optionally judged by a rule
* `resolve_or_prompt(value, *, is_valid, prompt, invalid_message)` — uses a value from the command line when it is good, otherwise asks; typed so the result has the type of the value
* Every prompt asks again until the answer is acceptable, explains a refusal in one warning line, and fails with a card only for a wrong call or a dead input
* One place reads a visible answer, so tests patch `builtins.input` once and Ctrl+C is never swallowed

#### Interaction

* `is_interactive()` — whether both standard input and standard output are terminals; the streams are read on every call and a missing or closed stream counts as "not a terminal"
* `require_interactive(reason=None)` — raises a card, with the reason, when there is nobody to ask

#### Reporting

* `print_choices(options, *, title=None)` — an aligned `key - description` list with the column as wide as the longest key
* `report_failures(results, *, describe, title)` — prints the failed items of a batch and returns whether everything succeeded, ready for `SystemExit`

#### Verbosity

* `resolve_verbosity(*, quiet=False, verbose=0, default_level=logging.WARNING)` — resolves `--quiet` and a counted `-v` / `-vv` into one logging level; `quiet` wins, one `-v` never makes the output quieter than the default

#### Exceptions

* The library defines no exceptions of its own; a wrong call raises `ParamError` and a missing terminal or a dead input raises `StateError`, both from `simplibs-exception`
* Error names: `CLI_CREATE_NEEDS_KIND`, `CLI_DEFAULT_NOT_IN_OPTIONS`, `CLI_NO_ANSWER_AVAILABLE`, `CLI_NOT_INTERACTIVE`, `CLI_OPTIONS_EMPTY`, `CLI_RANGE_EMPTY`            <!-- EVERY name from the code, no more, no less -->

#### Typing

* `py.typed` marker — the package ships its type information (declared in `package-data`, so it is part of the built wheel)

#### Documentation

* Main `README.md` with a quick start in four levels, the package structure, a quick reference and the table of all error names
* Detailed references in `docs/`: `README_CLI_PROMPTS`, `README_CLI_INTERACTION`, `README_CLI_REPORTING` and `README_CLI_VERBOSITY` — one card per function, with a view under the hood

#### Tests & CI

* GitHub Actions workflow (`.github/workflows/tests.yml`) running the test suite with coverage on Linux, Windows and macOS with Python 3.11, 3.12 and 3.13, and a `tests` badge in the README
* `dev` extra: `pytest>=9.0` and `pytest-cov>=5.0`

#### Dependencies

* `simplibs-exception` — the structured cards behind every error
* `simplibs-validate` — `@validate_call` on the public functions
* `simplibs-rules` — the message of a refusing `Rule` (`describe()`)
* `simplibs-path` — normalizing and creating the path in `prompt_path`
* `simplibs-style` — colors for warnings, headings and keys that disappear outside a terminal

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality (not used yet in this project)
