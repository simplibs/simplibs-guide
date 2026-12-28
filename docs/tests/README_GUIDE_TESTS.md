# 🧪 Guide: Tests

Status: ✅ **complete**. The pilot on `simplibs-extractor-css` is done (66 files from this guide, a brief and the code; 763 tests passed on the first run, coverage 99.86 %, the one missing branch closed by one more test); what it showed is added here. A second pilot, on `simplibs-extractor-html`, was written from the guide alone (1242 tests passed, coverage 100 % after one patch).

How the tests of a simplibs library are laid out, which tool tests which kind of code, what a test file
must contain, and when the tests are done. The guide describes the **ideal way for a new library and for
the repair of an old one**; where an existing library does it differently, the guide shows where that library
is going. Like the other guides it is a direction and not a law: a word like *must* below means the default
that has worked and the reason for it.

---

## 🧭 Table of Contents

* [Purpose and use](#purpose-and-use)
* [The guide at a glance](#the-guide-at-a-glance)
* [The layout of `tests/`](#the-layout-of-tests)
* [What gets a test file](#what-gets-a-test-file)
* [The principles](#the-principles)
* [The conventions](#the-conventions)
* [What is under test, what tests it](#what-is-under-test-what-tests-it)
* [Coverage](#coverage)
* [Checklist before the tests are done](#checklist-before-the-tests-are-done)
* [Open questions](#open-questions)

[⬅️ Back to the guide](../README_GUIDE.md)

---

## Purpose and use

This guide is written for three readers:

* **the author**, who hands over a library and wants a complete, consistent suite back;
* **the AI that writes the tests**, which receives the guide, a brief
  ([`TESTS_BRIEF.md.tmpl`](templates/TESTS_BRIEF.md.tmpl)) and the library's code and READMEs, and has
  to produce the whole suite without further explanation;
* **anyone who checks the tests** before a library is promoted to 1.0.0.

A suite written from this guide is delivered as marker batches and verified on the author's machine
([README_GUIDE_WORKFLOW](../collaboration/README_GUIDE_WORKFLOW.md)).

---

## The guide at a glance

| Document | What is in it | State |
|---|---|---|
| **README_GUIDE_TESTS.md** (this file) | purpose, layout, principles, conventions, tool choice, coverage, checklist | ✅ |
| [README_GUIDE_TESTS_EXCEPTION_FUNCTION](README_GUIDE_TESTS_EXCEPTION_FUNCTION.md) | `assert_exception_function`, the most used tool: raisers and every function that refuses, several and keyword arguments | ✅ |
| [section_testing_tools](sections/section_testing_tools.md) | the catalog of the other testing tools: when to reach for each, one example, a link to the library's README | 🟡 |
| [section_testing_recipes](sections/section_testing_recipes.md) | what to cover per kind of code, environment and global state, threads and async, definition folders and their summary checks, the public API test, the architecture test | 🟡 |
| [section_testing_setup](sections/section_testing_setup.md) | `pyproject.toml` (pytest, coverage, `py.typed`), `conftest.py`, `tests.yml`, badges | 🟡 |
| [README_GUIDE_WORKFLOW](../collaboration/README_GUIDE_WORKFLOW.md) | how files are handed over and changed: marker batches, `create_files`, apply scripts | 🟡 |
| [TESTS_BRIEF.md.tmpl](templates/TESTS_BRIEF.md.tmpl) | what the author hands over for a new library, and what comes back | ✅ |
| [templates/](templates/) | `conftest` (a menu of blocks) and the brief; `test_public_api`, `test_architecture`, `tests.yml` and the `pyproject` test block are among the templates of the skeleton in [src/simplibs/guide/templates/files/](../../src/simplibs/guide/templates/files/), `create_files` in its [scripts/](../../src/simplibs/guide/templates/scripts/) and `apply` in [structure/templates/scripts/](../structure/templates/scripts/) | ✅ |

---

## The layout of `tests/`

The tests **mirror `src/simplibs/<IMPORT>/`**, folder for folder.

```
tests/
├── conftest.py                        ◄── shared fixtures; restores global state after every test
├── test_public_api.py                 ◄── the root's `__all__`
├── test_architecture.py               ◄── the layout rules (the general part in every library)
├── constants/
│   └── test_SUCCESS_LEVEL.py
├── levels/
│   └── test_resolve_level.py
├── handlers/
│   ├── _validations/
│   │   └── test_raise_log_file_open_error.py
│   └── test_build_file_handler.py
└── core/
    └── test_SimpleLogger.py
```

Rules:

* **A code file `x.py` is tested by `test_x.py`** in the same relative folder. Leading underscores
  and letter case are kept: `_is_dumb_terminal.py` → `test__is_dumb_terminal.py`,
  `CODE_PATTERN.py` → `test_CODE_PATTERN.py`.
  *Why:* the mirror lets you find a missing test by comparing two trees, and a test file's name says
  at once what it tests.
* **No `__init__.py` in `tests/`.** It works because every test file is named after a code file, so the
  names are unique. If a collision ever appears, add `--import-mode=importlib` to `addopts` rather than
  adding `__init__.py` files.
* **`tests/integration/` is the one folder the mirror does not check** (`UNMIRRORED_FOLDERS` in `test_architecture.py`). It holds what belongs to no
  single file: the summary checks of a definition folder, the argument sweep, a run through several layers.
* **`conftest.py` lives in the root of `tests/`.** Template: [`templates/conftest.py.tmpl`](templates/conftest.py.tmpl), a **menu of blocks**: copy only the blocks the library needs.
  A library whose tests need nothing shared has no `conftest.py`; there is no need to create an empty one.
* **`test_public_api.py` and `test_architecture.py` are in every library.** The architecture test's general part (names, design notes, the mirror) is always on; its layer check only where the folders are layers. A *definition file* (a file that only assigns a value or composes one from ready logic, with its docstring as the hover) may have no design notes when its path is named in the list `DEFINITION_FILES` of the test; the list is empty in a new library, so the exception is a decision of the author. The layer check counts the imports under `TYPE_CHECKING` like any other, and the files in the root of the package are listed in `ROOT_FILES`; where the folders are not layers (or the only cycle lies in the `TYPE_CHECKING` blocks), `LAYERS` stays empty and the check is skipped with a reason. Templates: [`test_public_api.py.tmpl`](../../src/simplibs/guide/templates/files/test_public_api.py.tmpl), [`test_architecture.py.tmpl`](../../src/simplibs/guide/templates/files/test_architecture.py.tmpl); the rest of the setup is in [section_testing_setup](sections/section_testing_setup.md).

[▲ Back to top](#-table-of-contents)

---

## What gets a test file

* **Every code file** that holds logic or a value: constants, patterns, helpers, classes, public functions,
  actions, rules.
* **Every validation raiser** (`raise_*_error.py`), and every `validate_…` that builds its own error card (code guide 7.4), gets **its own test file**, written with
  [`assert_exception_function`](README_GUIDE_TESTS_EXCEPTION_FUNCTION.md). Four libraries (`text`, `path`, `file`, `extractor`)
  already do it this way, one file per raiser in the mirrored folder of the raiser (`_validations/`, in the folder of its logic or of its helper).
  *Why:* the mirror rule stays without exceptions, and a missing raiser test is visible in the tree.
* **Code that calls a raiser** does not repeat the raiser's checks; it asserts only that the right error
  comes out ([Conventions](#the-conventions), C4).
* **Definition-only folders** (a folder of one-line presets) get a test file per definition like every other folder: the mirror has no
  exceptions. The checks that only a whole folder can make are one optional summary test in `tests/integration/`
  (see [section_testing_recipes](sections/section_testing_recipes.md#definition-folders-summary-tests)).
* **`__init__.py` files** are not tested one by one; what they export is covered by the public API test.

[▲ Back to top](#-table-of-contents)

---

## The principles

1. **Expected values are written by hand, as literals.** If a test builds its expectation from the code under
   test, a wrong value in the code is repeated in the test and cancels out. Write `"\033[91m"`, not
   `ESCAPE_PREFIX + ANSI.FG_BRIGHT_RED + ESCAPE_SUFFIX`.
2. **A test checks one behavior and its name says which.** Names are sentences:
   `test_refuses_everything_that_is_not_a_bool`, `test_a_decorated_function_can_call_itself`.
3. **Many cases of one behavior go into a table; different behaviors go into different tests.**
4. **A test does not depend on the machine.** Environment variables, whether the output is a terminal and
   every global switch are set by the test and restored after it.
5. **Test the contract, not the implementation.** Private attributes are read only when the file under test
   *is* the private unit.
6. **Documented surprises are pinned down.** If a design note says "`"0"` counts as set", a test says it too,
   so a change is a decision.
7. **A test must be able to fail.** Coverage shows that a line ran, not that anything was checked; the
   mutation check proves it.
8. **A tool first.** For a kind of code that has a testing tool, the tool is the first choice: one declarative
   call replaces dozens of hand-written `assert`s ([the table below](#what-is-under-test-what-tests-it)).
9. **A test is deterministic.** Randomness is seeded (`random.Random(31)`), time, files and environment are
   controlled by the test, and no test depends on the order of the others.
10. **Test functions are annotated** (`-> None`, typed parameters). Comment banners (`# ----…` plus a title)
    may divide a long file into themes.

[▲ Back to top](#-table-of-contents)

---

## The conventions

The places where the suites written so far differ, **decided once**. Every library follows the column "Rule".

| # | Subject | Rule | Why |
|---|---|---|---|
| C1 | Names and docstrings | The name is a sentence; **no docstring** on a test and none at the top of a test module (the file name says it). A one-line comment only where the *reason* for a case is not obvious. | A docstring that repeats the name is a second copy that drifts. |
| C2 | Annotations | Test functions carry `-> None` and typed parameters (`subtests` is annotated `Any`, never `pytest.Item`; other fixtures such as `tmp_path` may stay untyped). | Four of five suites already do; one style across the system. |
| C3 | Tool calls | Every call of a testing tool passes **`verbose=False`**. When a contract fails and you need all failures at once, switch it to `True` for a moment and back. *Exception:* a test whose subject is the names of the subtests passes `verbose=True`, with a comment that says so. | A suite has a thousand tests; one line per test keeps `-v` readable and the first failure is enough to act on. |
| C4 | Asserting errors | The test of the **function that builds the card** (a raiser, or a `validate_…` with its error inside) asserts the whole card once (`assert_exception_function`). **Code that calls a raiser** asserts `ParamError` (or the documented class) and **`error_name`**; the wrapped built-in and the label only where they carry information. Never the message text. A refusal produced by `@validate_call` or `@validate_dataclass` is asserted by **class only** (`ValidationError`): its card belongs to the validate library and is pinned there; where the library has a mark, the test asserts that too. This is about the cards of the library itself; a `match=` on an exception of the user's function stays. | `error_name` is the only thing that proves *which* raiser fired; the card itself is already pinned in the raiser's test. |
| C5 | Raisers | One test file per raiser, and per `validate_…` that builds its own card, in the mirrored folder (`_validations/`, in the folder of its logic or of its helper). | Keeps the mirror rule without exceptions. |
| C6 | Coverage | 100 % of lines **and** branches, enforced (`fail_under = 100`, [Coverage](#coverage)). | A missing line is either a missing test or dead code; the build decides it. |
| C7 | `# pragma: no cover` | **Not used by default.** It fits only code that cannot run on that CI system (a Windows-only or POSIX-only branch) or an unreachable defensive line, always with the reason on the same line. A branch that only one Python version cannot reach is the same case, but first try another order of the checks so that it runs everywhere. | Without a reason a pragma hides a missing test; with 3 systems in CI a platform branch is otherwise a permanent gap. |
| C8 | Threads and waits | Every wait has a timeout and is released in `finally`. | A failing test must fail, not hang the run. |
| C9 | The contract of a parameter | A test never records a **break** of the contract of a parameter as the expected behaviour (a result shorter than `min_length` "without an error", a silent fallback to `None`). First the code is put right, then the test. | A test that fixes a fault in place makes the fault permanent. |
| C10 | Concurrency | A test of a state shared by threads (a shared context manager) uses the **worst order** (not the LIFO one), and does not repeat the lucky order many times. | The lucky order passes by chance; the unlucky one shows the real fault. |
| C11 | A renamed validator | When a validator is renamed because its meaning changed (`is_float` → `is_numeric`), its mirrored test is **renamed**, not deleted and written anew. | The mirror and the history of the test stay. |
| C12 | Protocols | A file of `typing.Protocol` classes has a test: a real class is accepted by the `runtime_checkable` protocol, an object without the required attributes is refused, and the annotated members agree with the class (`issubclass` cannot be used for a protocol with data members, so the check goes through the MRO or through `isinstance` of an instance). | A protocol that no longer matches its class is a quiet risk. |

[▲ Back to top](#-table-of-contents)

---

## What is under test, what tests it

Find the kind of code in the left column; reach for the tool in the middle first. Parameters are **not** copied
into this guide: the README of the library that ships the tool is the only source for them.

| Under test | Tool | More |
|---|---|---|
| **Validation raiser** (`raise_*_error`), a `validate_…` that raises its own error | `assert_exception_function` | [README_GUIDE_TESTS_EXCEPTION_FUNCTION](README_GUIDE_TESTS_EXCEPTION_FUNCTION.md) |
| **Code that calls a raiser** | plain `pytest.raises` + `error_name` (C4) | [Testing errors](#the-conventions) |
| **`Rule` subclass** | `assert_rule_contract` | [section_testing_tools](sections/section_testing_tools.md) |
| **`Action`**, sync or async; an action alias | `assert_action`, `assert_action_alias` | [section_testing_tools](sections/section_testing_tools.md) |
| **Exception class** | `assert_exception_class`, `exceptions_bulk_test` | [section_testing_tools](sections/section_testing_tools.md) |
| **Validated type** | `assert_type_contract` | [section_testing_tools](sections/section_testing_tools.md) |
| **A serializable type** (a value must survive the trip out and back) | `assert_round_trip` | [section_testing_tools](sections/section_testing_tools.md#assert_round_trip) |
| **`validate_*` wrapper** | `assert_validate_wrapper` | [section_testing_tools](sections/section_testing_tools.md) |
| **Regex term** | `assert_pattern` | [section_testing_tools](sections/section_testing_tools.md) |
| **Extractor profile** | `assert_profile` | [section_testing_tools](sections/section_testing_tools.md) |
| **`SimpleConstant` / `SimpleObject`, mixin, a batch of them** | `assert_simple_object`, `assert_simple_mixin`, `bulk_test` | [section_testing_tools](sections/section_testing_tools.md) |
| **One failing phase of a contract**, or a case the facade cannot express | the blades and atomic asserts | [section_testing_tools](sections/section_testing_tools.md#blades-and-atomic-asserts) |
| **Rule instance built from rule classes and operators** | plain `pytest`: a behavior table, no contract tool | [section_testing_recipes](sections/section_testing_recipes.md#what-to-cover-per-kind-of-code) |
| **Code that warns** | plain `pytest` (`pytest.warns`) | [Warnings](sections/section_testing_recipes.md#warnings) |
| **Registration into another library's registries** | plain `pytest` with an isolating fixture | [Environment and global state](sections/section_testing_recipes.md#environment-and-global-state) |
| **Anything else** (constants, patterns, helpers, classes, builders, switches, context managers) | plain `pytest` | [section_testing_recipes](sections/section_testing_recipes.md) |

[▲ Back to top](#-table-of-contents)

---

## Coverage

```bash
pytest --cov
```

runs the whole suite and prints the coverage table. The target is **100 % of lines and branches**, and it is
enforced, not hoped for. The settings live in `pyproject.toml` ([section_testing_setup](sections/section_testing_setup.md)):

```toml
[tool.coverage.run]
branch = true
source = ["simplibs.text"]

[tool.coverage.report]
show_missing = true
skip_empty = true
fail_under = 100
```

* With `source` set, the bare `--cov` is enough; the command is **the same in every library**, and so is `tests.yml`.
* A missing line is either a missing test or dead code; decide which, do not hide it ([C7](#the-conventions)).
* Coverage says that a line ran. **That it was checked is the job of the mutation check**: break the library in a few
  places (change a constant, drop a branch, swap two arguments) and confirm that tests fail. Done by hand so far.

[▲ Back to top](#-table-of-contents)

---

## Checklist before the tests are done

- [ ] The test tree mirrors the code tree; every code file has its test file (the mirror has no exceptions).
- [ ] Every raiser, and every `validate_…` that builds its own error, has its own test file written with `assert_exception_function`.
- [ ] Where a testing tool exists for the kind of code, it is used ([the table](#what-is-under-test-what-tests-it)).
- [ ] Every expected value is a hand-written literal.
- [ ] Every refusal asserts `error_name` (C4); no test asserts a message text.
- [ ] No test depends on the real environment, the terminal, the clock or the order of the tests.
- [ ] Test names are sentences, no test has a docstring, every test function is annotated (C1, C2).
- [ ] Every tool call passes `verbose=False` (C3).
- [ ] The public API test lists every name of `__all__`.
- [ ] `test_public_api.py` and `test_architecture.py` exist (the layer check filled in only where the folders are layers).
- [ ] Coverage of lines and branches is 100 % and `fail_under = 100` is set; every `pragma: no cover` has its reason (C7).
- [ ] A mutation check was done for the new files.
- [ ] The whole suite ran on the author's machine; the summary line and the coverage table were reported.

[▲ Back to top](#-table-of-contents)

---

## Open questions

Seen, **not yet decided**:

* **Libraries to bring in line** (seen on 25 December 2026). `logger` annotates almost no test, uses `assert_simple_object` where the
  others use `assert_action`/`assert_rule_contract`, and its `pyproject.toml` has no `fail_under`; `cli` has neither
  `test_public_api.py` nor `test_architecture.py`, and a few of its tests have docstrings.
* **A guide for building a new testing tool** is missing; the shared contract of the tools is its beginning.
* **Mutation testing as a tool** (today by hand) and **a shared test-support module** for fakes that repeat in
  several files (`FakeStream`) are open.
* **Tests of the `tools` kind** (functions and decorators outside a class) are not covered yet.
* **The registry fixture reaches into a private module of another library** (`simplibs.extractor.registry._helpers`); the add-ons repeat the same lines, so it is time to ask that library for a public test helper.

[▲ Back to top](#-table-of-contents)
