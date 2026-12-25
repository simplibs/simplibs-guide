# 🧪 Test setup: `pyproject.toml`, `conftest.py`, CI and badges

Status: 🟡 **in use**. Written from the `pyproject.toml` files of `extractor`, `text` and `serialize` and the `tests.yml` of `extractor`; the GitHub Actions versions were looked up in July 2026 and must be checked again when you copy.

Everything outside the test files that a library needs to be tested the same way as the others. **None of it differs between libraries
except the package name**, and each part has a template, linked in the table below.

---

## 🧭 Table of Contents

* [What a library has](#what-a-library-has)
* [`pyproject.toml`](#pyprojecttoml)
* [`py.typed`](#pytyped)
* [`conftest.py`](#conftestpy)
* [The two files every library has](#the-two-files-every-library-has)
* [CI: `tests.yml`](#ci-testsyml)
* [Badges](#badges)
* [Running the tests locally](#running-the-tests-locally)
* [`.gitignore`](#gitignore)
* [Checklist for a new library](#checklist-for-a-new-library)
* [A library with a `testing` sub-package](#a-library-with-a-testing-sub-package)
* [Open questions](#open-questions)

[⬅️ Back to README_GUIDE_TESTS](../README_GUIDE_TESTS.md)

---

## What a library has

| File | What it is for | Template |
|---|---|---|
| `pyproject.toml` (test part) | the `dev` extra, pytest, coverage with the floor, `py.typed` in the wheel | [`pyproject.toml.tmpl`](../../../src/simplibs/guide/templates/files/pyproject.toml.tmpl) |
| `src/simplibs/<IMPORT>/py.typed` | the marker that the package is typed | an empty file |
| `tests/conftest.py` | shared fixtures, only if needed | [`conftest.py.tmpl`](../templates/conftest.py.tmpl) |
| `tests/test_public_api.py` | the root's `__all__` | [`test_public_api.py.tmpl`](../../../src/simplibs/guide/templates/files/test_public_api.py.tmpl) |
| `tests/test_architecture.py` | the layout rules | [`test_architecture.py.tmpl`](../../../src/simplibs/guide/templates/files/test_architecture.py.tmpl) |
| `.github/workflows/tests.yml` | the test run on three systems and four Python versions | [`tests.yml.tmpl`](../../../src/simplibs/guide/templates/files/tests.yml.tmpl) |
| `.gitignore` | keeps coverage and cache files out of the repository | [below](#gitignore) |

[▲ Back to top](#-table-of-contents)

---

## `pyproject.toml`

The test part is the same in every library; only the name changes (`<IMPORT>` below) ([template](../../../src/simplibs/guide/templates/files/pyproject.toml.tmpl)):

```toml
[project.optional-dependencies]
dev = [
    "pytest>=9.0",          # the `subtests` fixture is built in since pytest 9.0
    "pytest-cov>=5.0",
]

[tool.pytest.ini_options]
testpaths = ["tests"]
pythonpath = ["src"]
addopts = "-v -rs"                                # -rs lists every skipped test with its reason

[tool.coverage.run]
branch = true
source = ["simplibs.<IMPORT>"]

[tool.coverage.report]
show_missing = true
skip_empty = true
fail_under = 100

[tool.setuptools.packages.find]
where = ["src"]

[tool.setuptools.package-data]
"simplibs.<IMPORT>" = ["py.typed"]                  # without this section py.typed is NOT in the wheel
```

| Key | Why |
|---|---|
| `pytest>=9.0` | the `subtests` fixture is built into pytest since 9.0; the testing tools need it |
| `testpaths = ["tests"]` | `pytest` with no argument runs the suite |
| `pythonpath = ["src"]` | the tests import the library from `src/` without an install step |
| `addopts = "-v -rs"` | one line per test, and **every skip with its reason**, so a skip that should not be there is visible |
| `branch = true` | lines **and** branches count ([C6](../README_GUIDE_TESTS.md#the-conventions)) |
| `source = ["simplibs.<IMPORT>"]` | what is measured; with it set, the bare `--cov` in CI is enough, so the command is the same everywhere |
| `fail_under = 100` | the build fails below 100 % ([C6](../README_GUIDE_TESTS.md#the-conventions)); a local run of the pilot confirmed that `pytest-cov` takes it from this file (a run below ends with a "Coverage failure … fail-under=100" line); the CI run is still to be confirmed |
| `show_missing`, `skip_empty` | the report lists the missing line numbers and leaves out empty `__init__.py` files |
| `package-data` | **without it `py.typed` is not in the wheel** and type checkers ignore the package |

When the CI matrix gains or loses a Python version, the classifiers (`Programming Language :: Python :: 3.14`), `requires-python` and the README badge are changed
**in the same commit**; the three must say the same.

[▲ Back to top](#-table-of-contents)

---

## `py.typed`

An empty file `src/simplibs/<IMPORT>/py.typed` next to the package's `__init__.py`, plus the `package-data` line above, plus the classifier
`Typing :: Typed`. Two checks keep it honest:

* **`test_public_api.py`** asserts the file exists next to the package ([template](../../../src/simplibs/guide/templates/files/test_public_api.py.tmpl));
* **the built wheel contains it:** `python -m build`, then `python -m zipfile -l dist/*.whl` and look for `py.typed`.

[▲ Back to top](#-table-of-contents)

---

**A type check** is an optional local step (`mypy src/simplibs/<IMPORT>`). The CI of the template does not run it, so
`Typing :: Typed` says that the types are shipped, not that they were checked. The full types of a decorated function reach
a user only when the library of the decorator ships `py.typed` too (`simplibs-validate` from 1.0.0).

## `conftest.py`

`tests/conftest.py` holds what **several test files** share, and nothing else.

* **A library whose tests need nothing shared has no `conftest.py`.** An empty file is not created.
* **The template is a menu of blocks**, not a file to copy whole. Take the blocks the library needs:

  | Block | When |
  |---|---|
  | **A** isolate a dependency's global switch (autouse) | the library prints through a library with a global switch (colors, verbosity) |
  | **B** snapshot the module-level registries (autouse) | the library has a registry that tests change |
  | **C** a clean environment (opt-in) | a test reads environment variables |
  | **D** platform markers and fixtures | code or tests that only some systems can run (links, permissions, locks) |
  | **E** real minimal objects | tests need an instance of a class from another library (`Action`, `Rule`) |
  | **F** shared seeded test data (session) | several test files compare two ways of doing the same thing on one sample set |

* **Every fixture and helper in it has a one-line docstring**; what the fixture is for is not in its name. (C1 is about tests, not about fixtures.)
* **A fixture used by a single file stays in that file.** (A registry fixture used only by the tests of one registration function lives in that function's test file; a seeded sample set that several files use is block F.)
* **Autouse fixtures restore state in `finally`**, and move an attribute or `clear()`/`update()` a container; they never rebind a name.

The recipe behind each block is in [section_testing_recipes](section_testing_recipes.md#environment-and-global-state) and
[Platforms and the file system](section_testing_recipes.md#platforms-and-the-file-system).

[▲ Back to top](#-table-of-contents)

---

## The two files every library has

* **`tests/test_public_api.py`** is in **every** library, because every library has a root with an `__all__`. It lists the public names by hand, in
  groups, and checks them ([recipe](section_testing_recipes.md#test_public_apipy-the-one-place-a-user-meets-the-library)).
  Template: [`test_public_api.py.tmpl`](../../../src/simplibs/guide/templates/files/test_public_api.py.tmpl); the generator fills in `PACKAGE_NAME`, and `EXPECTED` is written by hand.
  Until it is filled in the test fails, which is the reminder.
* **`tests/test_architecture.py`** is in **every** library. The **general part** is mandatory: files named after what they define,
  `_DESIGN_NOTES` as the last statement (except the definition files named in `DEFINITION_FILES`, empty by default), the mirror of `src/` and `tests/` in both directions. The **layer check** only where the folders are layers
  that import from the left: fill `LAYERS`; with an empty list the test is skipped **with a reason**. The test sees **every** import of a file, also one inside a function and one under `TYPE_CHECKING`. A circle that cannot be cut (code guide 4.5) is allowed by a line in `ALLOWED_UPWARD_IMPORTS`: the file, the layer it imports from, and the reason. A line that no import uses any more fails the test.
  The rules of the code guide that a script can measure are checked too: every folder with sources has an `__init__.py`; the registry of every So are two things of the notes and imports: a sub-package with notes has its registry table, and a relative import stands under its anchor (`..` under `# Outers`, `.` under `# Inners`, no empty anchor).
  `__init__.py` lists everything inside the folder; every `raise_…` is annotated `-> NoReturn`; a card field with one line is a string and not a one-element
  tuple; the step numbers in the comments of a function never go down; a name with an underscore is reached only from the folder that holds it and from below
  (a `shared_api/` folder may reach into it). What needs judgement (style, spelling, the language of comments) is left to the author.
  A **settings module**, where the user overrides a hook as an attribute of the module (`constant/settings/logging.py`), defines several names on purpose: it is listed in `SETTINGS_MODULES` and is excused from the rule "named after what it defines".
  When `new` is run on an existing library, `test_architecture.py` and `test_public_api.py` come with `TODO`s and are the **first** tests to fill in: they are the source of truth about the layout and the public API.
  Template: [`test_architecture.py.tmpl`](../../../src/simplibs/guide/templates/files/test_architecture.py.tmpl).
* **A library with a mark** (code guide 7.6) adds `tests/exceptions/test_Simplibs<Name>Error.py` with its first card, from
  [`test_exception_origin.py.tmpl`](../templates/test_exception_origin.py.tmpl). `new` does not make it.

[▲ Back to top](#-table-of-contents)

---

## CI: `tests.yml`

The file is `.github/workflows/tests.yml`, and it is **the same in every library**. Template: [`tests.yml.tmpl`](../../../src/simplibs/guide/templates/files/tests.yml.tmpl).

```yaml
name: tests

on:
  push:
    branches: [main]
  pull_request:
  workflow_dispatch:

permissions:
  contents: read

jobs:
  test:
    name: ${{ matrix.os }} / Python ${{ matrix.python }}
    runs-on: ${{ matrix.os }}
    strategy:
      fail-fast: false
      matrix:
        os: [ubuntu-latest, windows-latest, macos-latest]
        python: ["3.11", "3.12", "3.13", "3.14"]

    steps:
      - uses: actions/checkout@v7

      - uses: actions/setup-python@v6
        with:
          python-version: ${{ matrix.python }}
          cache: pip
          cache-dependency-path: pyproject.toml

      - name: Install the package with its dev dependencies
        run: |
          python -m pip install --upgrade pip
          python -m pip install -e ".[dev]"

      # -rs (in addopts) lists every skipped test with its reason, so a skip that should not be there is visible
      - name: Run the tests with coverage
        run: python -m pytest --cov --cov-report=term-missing
```

What each part does and why:

| Part | Why |
|---|---|
| `push` to `main`, `pull_request`, `workflow_dispatch` | every change is tested, and a run can be started by hand |
| `permissions: contents: read` | the job needs nothing but to read the code |
| a matrix of **3 systems × 4 Pythons** (12 jobs) | Windows, Linux and macOS differ in files, links, permissions and terminals; the Pythons are those the library claims |
| `fail-fast: false` | one failing job does not hide the others; you see all the combinations that break |
| `cache: pip` with `cache-dependency-path: pyproject.toml` | the dependencies are cached until `pyproject.toml` changes |
| `pip install -e ".[dev]"` | the package and the `dev` extra (`pytest`, `pytest-cov`) |
| `pytest --cov --cov-report=term-missing` | **no package name in the command**: `source` and `branch` come from `pyproject.toml`, the floor is `fail_under`, so the file does not change per library |
| no `-q` | `-q` would cancel the `-v` of `addopts` |

* **The file name is part of the badge URL.** Rename the file and the badge breaks ([Badges](#badges)).
* **A code branch that cannot run on one of the three systems** is the one case for `# pragma: no cover` with a reason ([C7](../README_GUIDE_TESTS.md#the-conventions)), because
  the floor applies to every job, not to their sum.
* **Versions of the actions.** At the time of writing (July 2026) the latest majors were `actions/checkout@v7` and `actions/setup-python@v6`. The
  older `@v4` and `@v5` still work but run on a runtime GitHub is retiring. **Look up the current majors when you copy the template.**
* **The Python matrix** follows the library's `requires-python`: from the oldest supported to the newest stable. A pre-release line is added to the matrix only when you want its
  early warnings, and `3.15` in a matrix means whatever release currently carries that name.

[▲ Back to top](#-table-of-contents)

---

## Badges

The first block of the library's main README has four badges ([README guide](../../readme/README_GUIDE_MAIN_README.md)):

```markdown
[![PyPI](https://img.shields.io/pypi/v/simplibs-<NAME>)](https://pypi.org/project/simplibs-<NAME>/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-<NAME>/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-<NAME>/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-<NAME>/actions)
```

* **The `tests` badge belongs to `tests.yml`**: green when the last run on `main` passed, red when any of the 12 jobs failed. It says nothing about the percentage of
  coverage; the percentage is enforced by `fail_under`, not displayed.
* **The `Python` badge, `requires-python` and the classifiers say the same.** The badge is the lower bound; the classifiers list every version of the matrix.
* There is **no coverage-percentage badge**; it would need an outside service, and the floor already makes the number 100.

[▲ Back to top](#-table-of-contents)

---

## Running the tests locally

```bash
python -m pip install -e ".[dev]"          # once
python -m pytest                           # the suite; every skip is listed with its reason
python -m pytest --cov --cov-report=term-missing   # the same with the coverage table and the floor
python -m pytest tests/prompts/test_prompt_int.py   # one file
python -m pytest -k "contract"             # tests whose name contains the word
python -m pytest -x                        # stop at the first failure
```

What to send back after a run: **the summary line** (`NNN passed, N skipped in …`), **the coverage table** (the `Missing` column), and **the full text of every failure**.

[▲ Back to top](#-table-of-contents)

---

## `.gitignore`

```gitignore
__pycache__/
*.py[cod]
.pytest_cache/
.coverage
.coverage.*
htmlcov/
dist/
build/
*.egg-info/
```

The `cli` library has a `.coverage` file in its root: check that it is ignored and not committed.

[▲ Back to top](#-table-of-contents)

---

## Checklist for a new library

- [ ] `pyproject.toml` has the test part with `fail_under = 100`, `source` set to the package and `package-data` for `py.typed`.
- [ ] `src/simplibs/<IMPORT>/py.typed` exists; the wheel contains it.
- [ ] `tests/test_public_api.py` and `tests/test_architecture.py` exist and pass (layers filled in or skipped with a reason).
- [ ] `tests/conftest.py` exists only if some block of the menu is needed.
- [ ] `.github/workflows/tests.yml` is the template, unchanged.
- [ ] The README badges point to the right `<NAME>` and to `tests.yml`; Python badge, `requires-python` and classifiers agree.
- [ ] `.gitignore` covers coverage and cache files.
- [ ] `python -m pytest --cov --cov-report=term-missing` passes locally with the floor met.

[▲ Back to top](#-table-of-contents)

---

## A library with a `testing` sub-package

A library with a `testing` sub-package (`exception`, `serialize`, `regex`, …) ships it in the wheel, and the tools import `pytest`. It keeps **two extras**: `dev` is the one of the template (with `pytest-cov`) for the people who work
on the library, and `testing` (`pip install simplibs-<NAME>[testing]`) names `pytest` for the users of the tools. The root of the package must **not** import `testing` (the layer check keeps `testing` as the right-most layer).

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **The older libraries** still have the older `tests.yml` (`@v4`, `@v5`, three Pythons, the package name in the command) and a `pyproject.toml` without `fail_under`; they are brought in line
  when each is next touched.
* **A publishing workflow** (build and upload to PyPI) is not covered; no library has one yet.

[▲ Back to top](#-table-of-contents)
