# 📦 Guide: The Project Around the Code

Status: ✅ written from `simplibs-style` (every rule below was applied there and checked).

What a library repository contains besides the code, what every file must say, and how to check
that the files agree with each other and with the code. Templates for each file are in
[`templates/`](templates/).

---

## 🧭 Table of Contents

* [The final repository structure](#the-final-repository-structure)
* [`pyproject.toml`](#pyprojecttoml)
* [`py.typed`](#pytyped)
* [`LICENSE`](#license)
* [`CHANGELOG.md`](#changelogmd)
* [`tests.yml` and the tests badge](#testsyml-and-the-tests-badge)
* [Things that agree with each other](#things-that-agree-with-each-other)
* [Release checklist](#release-checklist)
* [Gotchas found in practice](#gotchas-found-in-practice)
* [Open questions](#open-questions)

[⬅️ Back to the guide](README_GUIDE.md)

---

## The final repository structure

```
simplibs-<name>/
├── .github/
│   └── workflows/
│       └── tests.yml              ◄── tests on 3 systems × 3 Python versions; feeds the README badge
├── docs/
│   └── README_<NAME>_<DOMAIN>.md  ◄── one per domain of the code (see README_GUIDE_DOCS.md)
├── src/
│   └── simplibs/                  ◄── a namespace package: NO __init__.py in this folder, ever
│       └── <name>/
│           ├── __init__.py        ◄── the public API and __all__
│           ├── py.typed           ◄── an empty marker file
│           └── …                  ◄── the domains of the code (see README_GUIDE_CODE.md)
├── tests/                         ◄── must contain tests (see README_GUIDE_TESTS.md)
├── CHANGELOG.md
├── LICENSE
├── README.md
└── pyproject.toml
```

**Why `src/simplibs/` has no `__init__.py`.** All simplibs libraries share the name `simplibs` and
install side by side into it. An `__init__.py` there would make one library own the folder and
hide the others. The build finds the sub-packages anyway (checked: a wheel built from this layout
contains every module of `simplibs.style`).

---

## `pyproject.toml`

Template: [`templates/pyproject.template.toml`](../templates/pyproject.template.toml).

| Field                         | Rule                                                                                         |
|-------------------------------|----------------------------------------------------------------------------------------------|
| `build-system.requires`       | `setuptools>=77.0.3`. The SPDX string in `license` needs setuptools 77 or newer.             |
| `name`                        | `simplibs-<name>` — a hyphen on PyPI, a dot in the import (`simplibs.<name>`).               |
| `version`                     | The same as the top entry of `CHANGELOG.md`.                                                 |
| `description`                 | One sentence: what it does and what is different about it.                                   |
| `readme`                      | `README.md`. Links in it must work on PyPI — see [README_GUIDE_DOCS](README_GUIDE_DOCS.md).  |
| `license`                     | `"MIT"`, and a `LICENSE` file in the root.                                                   |
| `requires-python`             | `>=3.11`. The README badge and the "Requires Python" sentence say the same.                  |
| `keywords`                    | Topic words, then always `simplibs`, `simplibs-<name>`, `developer-tools`.                   |
| `classifiers`                 | `Development Status :: 3 - Alpha` while `0.x`; Python 3.11, 3.12, 3.13; `Typing :: Typed`; one topic classifier that fits. |
| `dependencies`                | **Only what the code imports.** A lower bound for every entry. Nothing "just in case".       |
| `project.urls`                | Homepage, Repository, Issues, Changelog — the four, all on GitHub.                           |
| `optional-dependencies.dev`   | `pytest>=9.0`, `pytest-cov>=5.0`, plus a test-only dependency **of this library** if it has one. |
| `tool.pytest.ini_options`     | `testpaths = ["tests"]`, `pythonpath = ["src"]`, `addopts = "-v -rs"`.                       |
| `tool.coverage.*`             | `branch = true`, `source = ["simplibs.<name>"]`, `show_missing`, `skip_empty`.               |
| `tool.setuptools.packages.find` | `where = ["src"]`.                                                                         |
| `tool.setuptools.package-data`  | `"simplibs.<name>" = ["py.typed"]` — **required**, see the gotchas below.                  |

Rules behind the table:

* **Dependencies are checked against the imports**, not remembered. List them with
  `grep -rhn "^from simplibs\|^import simplibs" src` and compare with `dependencies`.
* **`dev` holds only test tools.** A reference parser used by the tests of one library belongs to
  that library's `dev`, never into the template.
* **`pytest>=9.0`** is the real minimum when tests use the `subtests` fixture (it was a separate
  plugin before 9.0). A lower bound that is lower than what the tests need only works while pip
  happens to install the newest version.

---

## `py.typed`

An **empty file** next to `__init__.py`: `src/simplibs/<name>/py.typed`. It tells type checkers
(mypy, pyright) that the package ships its own annotations. Without it they treat the library as
untyped and its users lose every annotation.

Two things are needed, and the second is the one that gets forgotten:

1. The file exists.
2. `pyproject.toml` declares it: `[tool.setuptools.package-data]` → `"simplibs.<name>" = ["py.typed"]`.

**Checked in practice:** a wheel built *with* the `package-data` section contains
`simplibs/<name>/py.typed`; the same project *without* it does not. Verify after every change of
the packaging:

```bash
python -m pip wheel . --no-deps -w dist
python -m zipfile -l dist/*.whl | grep py.typed        # must print one line
```

---

## `LICENSE`

Template: [`templates/LICENSE.template`](../templates/LICENSE.template) (MIT).

* The file is in the repository root and is named exactly `LICENSE` — the README badge links to
  `…/blob/main/LICENSE`.
* The year is the year of the first release; the holder is the author.
* `pyproject.toml` says `license = "MIT"`, the README says "MIT License". All three agree.

---

## `CHANGELOG.md`

Template: [`templates/CHANGELOG.template.md`](../templates/CHANGELOG.template.md).

**Format.** [Keep a Changelog](https://keepachangelog.com/) and [Semantic Versioning](https://semver.org/).
One entry per release: `## [0.1.0] - YYYY-MM-DD`, newest on top, the legend at the end.

**Structure of an entry.**

```
## [x.y.z] - date
### ✨ Added          (or 🔄 Changed / 🐛 Fixed / 📋 Improved / ⚠️ Deprecated / 🗑️ Removed)
#### <Domain>          one per domain of the code, named like its docs/ README
#### Exceptions
#### Typing
#### Documentation
#### Tests & CI
#### Dependencies
```

**Rules.**

* **One bullet, one fact.** Written as `` `name(params)` — what it does ``.
* **Every public name is there**, and nothing that is not in the code.
* **Lists and counts are exact and checked against the code.** The error names must be exactly
  the names in `error_name="…"`; "sixty-two presets" must be sixty-two. *(In `simplibs-style` this
  rule caught a missing error name — one of twelve.)*
* **Behavior is named, not only the name.** If a context manager is also a decorator, or refuses to
  be used as a `bool`, the entry says so.
* **Claims about other libraries are not made here.** "Catchable as `TypeError`" is a fact about
  `simplibs-exception`; state it only when it is verified there.
* **The date is the release date.** Write it when the version is released, not before.
* **The version equals `pyproject.toml`.**

---

## `tests.yml` and the tests badge

Template: [`templates/tests.template.yml`](templates/tests.template.yml).

**What it does.** On every push to `main`, every pull request and on demand, it installs the package
with its `dev` extra and runs the tests with coverage on Ubuntu, Windows and macOS with Python 3.11,
3.12 and 3.13 — nine independent jobs (`fail-fast: false`, so one failure does not hide the others).

**The only line that changes between libraries** is the last one: `--cov=simplibs.<name>`.

**To switch it on:**

1. Put the file at `.github/workflows/tests.yml` in the **repository root** (not in `src/`).
2. Push to `main`. The first run starts by itself; until it has finished the badge shows "no status".
3. Add the badge to the README, under the three others, with the library name replaced:
   ```markdown
   [![tests](https://github.com/simplibs/simplibs-<name>/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-<name>/actions)
   ```
   The name in the URL (`tests.yml`) is the file name; the label on the badge is `name: tests`.
4. On PyPI the README is frozen at release time, so the badge appears with the first release whose
   README contains it. The repository must be public.

**Rules.**

* `tests/` must contain tests. An empty folder makes pytest exit with code 5 and the whole run red.
* Tests that depend on the environment (variables, whether the output is a terminal, a global
  switch) must set that environment themselves and restore it — CI machines, Windows and macOS all
  differ. In `simplibs-style` that means an autouse fixture that removes `NO_COLOR`, `FORCE_COLOR`
  and `TERM` with `monkeypatch.delenv(..., raising=False)` and calls `reset_styles_enabled()` after
  each test.
* `-q` on the command line and `-v` in `addopts` cancel each other out; that is intended — the CI log
  stays short and `-rs` still lists every skip.
* **Action versions.** The template uses `actions/checkout@v4` and `actions/setup-python@v5`, which
  still run. Newer majors exist (as of July 2026: `checkout` v7, `setup-python` v6). Check the
  release notes and raise them in all libraries at once; `dependabot` with the `github-actions`
  ecosystem can do it for you.

---

## Things that agree with each other

The files above repeat facts. Each fact has **one source**; the others are checked against it.

| Fact                     | Source                    | Must also match                                                  |
|--------------------------|---------------------------|------------------------------------------------------------------|
| version                  | `pyproject.toml`          | top entry of `CHANGELOG.md`                                      |
| Python 3.11+             | `requires-python`         | README badge, "Requires Python", classifiers, the CI matrix      |
| dependencies             | imports in the code       | `pyproject.toml`, README "Installation", changelog "Dependencies" |
| public names             | `__all__`                 | main README, changelog, the helper README of the domain          |
| error names              | `error_name="…"` in code  | main README table, changelog, the helper READMEs                 |
| license                  | `LICENSE`                 | `pyproject.toml`, README badge and footer                        |
| package name / import    | `pyproject.toml` `name`   | README badges and URLs, `tests.yml` `--cov=`, coverage `source`  |

[`templates/check_docs.py`](templates/check_docs.py) checks the last three rows against the code
automatically (links, error names, public names). The rest is on the release checklist.

---

## Release checklist

- [ ] All nine CI jobs are green.
- [ ] `version` in `pyproject.toml` = the top entry of `CHANGELOG.md`; the date is the release date.
- [ ] `dependencies` = what the code imports (checked by `grep`), each with a lower bound.
- [ ] `python templates/check_docs.py --package src/simplibs/<name> --prefix <PREFIX>_` prints `OK`.
- [ ] Every example in the documentation was run against the code.
- [ ] A wheel built locally contains `py.typed`.
- [ ] README: four badges, "Requires Python" matches `requires-python`, all links to `docs/` are absolute GitHub URLs.
- [ ] `LICENSE` exists in the root.
- [ ] The "About simplibs" part of the README is identical to the newest library's.

---

## Gotchas found in practice

| What happened / what to know                                                           | What to do                                                        |
|----------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| `py.typed` is **not** in the wheel unless `package-data` names it (checked, setuptools 68). | Keep the `package-data` section; verify with `zipfile -l`.     |
| `license = "MIT"` fails to build with setuptools older than 77.                        | `requires = ["setuptools>=77.0.3"]`.                              |
| `pytest>=7.0` looked fine but `subtests` is built in only since pytest 9.0.            | Declare `pytest>=9.0`.                                            |
| A dev dependency of one library (`markdown-it-py`) was about to be copied into another. | `dev` = the shared test tools + this library's own, nothing else. |
| The badge shows "no status" right after adding the workflow.                           | Wait for the first run on `main`.                                 |
| The changelog listed 11 of 12 error names.                                             | Compare the lists mechanically (`check_docs.py`).                 |

---

## Open questions

Things seen but **not yet decided**; mark them when they are:

* **Line endings.** Some source files in `simplibs-style` have `CRLF` endings and some `LF`. A
  `.gitattributes` (`* text=auto eol=lf`) would make the repository uniform.
* **`.gitignore`.** Not seen in this work; define the standard one once.
* **Release process.** How a version is tagged and published to PyPI is not described yet.
* **Versions of GitHub Actions.** One decision for all libraries (see above).

[▲ Back to top](#-table-of-contents)
