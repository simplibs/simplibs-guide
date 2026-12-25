# 🏗️ Guide: The Structure of a Library

Status: 🟡 **in use**: all nine chapters are written; the first tools exist (the command `simplibs-guide`, [chapter 6](#the-commands-of-simplibs-guide)), the rest is in chapter 9. Written from the repositories of `extractor`, `extractor-python`, `cli`, `logger`, `text` and `file`, and from the templates in [`templates/`](templates/).

What a simplibs library has **around its code**: the files in the root of the repository, how they are named, which of them are copied, which are filled in and which
appear by themselves. The code is in the [code guide](../code/README_GUIDE_CODE.md), the tests in the [tests guide](../tests/README_GUIDE_TESTS.md), the helper READMEs in
the [helper README guide](../readme/README_GUIDE_HELPER_READMES.md), the main README in the [main README guide](../readme/README_GUIDE_MAIN_README.md).

Like the other guides it is a direction and not a law: it describes the ideal way for a new library, and where an older library differs, the guide shows where that library is going.

---

## 🧭 Table of Contents

* [0. How to read this guide](#0-how-to-read-this-guide)
* [1. The repository at a glance](#1-the-repository-at-a-glance)
* [2. Names: one name, three shapes](#2-names-one-name-three-shapes)
* [3. Five kinds of file](#3-five-kinds-of-file)
* [4. File by file](#4-file-by-file)
* [5. What appears by itself](#5-what-appears-by-itself)
* [6. Outside the repository](#6-outside-the-repository)
* [7. The same fact in several places](#7-the-same-fact-in-several-places)
* [8. Checklists](#8-checklists)
* [9. Open questions](#9-open-questions)

---

## 0. How to read this guide

This guide is written for three readers:

* **the author**, who starts a new library and wants the same start every time;
* **the AI assistant** that helps with it and must not need the whole history explained again;
* **anyone who checks a library** before it is promoted to 1.0.0.

Every rule has the same shape: **the rule, the reason, an example, and when it does not apply**. The reason matters most: a rule that is understood is remembered, a rule that is only obeyed is forgotten.

The files themselves are in [`src/simplibs/guide/templates/`](../../src/simplibs/guide/templates/) (so that the commands of `simplibs-guide` find them after `pip install`), and [`MANIFEST.toml`](../../src/simplibs/guide/templates/MANIFEST.toml) there says which template becomes which file. The guide explains **why** the files look as they do; the templates **are** the files.

### Three things you will meet in a template

| What | Looks like | Who fills it in | Why it is written this way |
|---|---|---|---|
| **A token** | `@@NAME@@` | the generator, or you by hand | the value follows from the name of the library, so nobody types it twice and nobody types it wrongly |
| **A `TODO(simplibs)`** | `TODO(simplibs): one sentence …` | **you** | the value cannot be derived, someone has to think of it; the word is the same everywhere, so one search finds every place that is not finished |
| **A `<PLACEHOLDER>`** | `<One bold sentence.>` | **you** | in a long README text a hint in angle brackets reads better than a `TODO`; the main README guide is built on it |

[▲ Back to top](#-table-of-contents)

---

## 1. The repository at a glance

A finished library has **exactly these things in the root of its repository** (`extractor-python` as the example):

```
simplibs-extractor-python/
├── .github/workflows/tests.yml    ◄── the test run on three systems (a copy)
├── docs/                          ◄── the helper READMEs
├── src/simplibs/extractor_python/
│   ├── __init__.py                ◄── the root of the library (filled in)
│   ├── py.typed                   ◄── the marker "this package is typed" (empty)
│   └── …                          ◄── the code
├── tests/                         ◄── the tests, a mirror of the code
├── .gitattributes                 ◄── how git treats line endings (a copy)
├── .gitignore                     ◄── what git leaves out (a copy)
├── CHANGELOG.md                   ◄── what changed in each version (filled in)
├── LICENSE                        ◄── the MIT licence (the year is filled in)
├── pyproject.toml                 ◄── the identity and the settings of the package (filled in)
└── README.md                      ◄── the front page (filled in)
```

*Why a short list:* a reader who opens the repository sees the whole library at a glance, and a reader who finds an eleventh item knows it does not belong there.

**Rule:** at upload nothing else is **in the repository**. The working files are kept out of git: the tools of the author lie in `__DOC__/_tools/`, and a copy that the author puts in the root for a session has a name that every `.gitignore` leaves out; the rest (notes, old versions) lives in `__DOC__/` ([chapter 6](#6-outside-the-repository)).

### Every item in one table

| Item | What it is | Who makes it | In the repository? |
|---|---|---|---|
| `.github/workflows/tests.yml` | the CI test run | copied from the template | ✅ |
| `docs/` | helper READMEs; the generator makes the folder, and git keeps it from the first README on | the author, by the [helper README guide](../readme/README_GUIDE_HELPER_READMES.md) | ✅ |
| `src/simplibs/<IMPORT>/` | the code | the author, by the [code guide](../code/README_GUIDE_CODE.md) | ✅ |
| `tests/` | the tests | the author, by the [tests guide](../tests/README_GUIDE_TESTS.md) | ✅ |
| `.gitattributes`, `.gitignore`, `LICENSE` | git settings, the licence | copied or derived from the template | ✅ |
| `CHANGELOG.md`, `pyproject.toml`, `README.md` | history, identity, front page | filled in from the template | ✅ |
| `.git/` | the history of the repository | `git init` | ❌ (it is the repository) |
| `.venv/`, `.idea/` | the virtual environment, the editor settings | PyCharm or you | ❌ |
| `dist/`, `build/`, `*.egg-info/` | what a build leaves | `python -m build`, setuptools | ❌ |
| `.coverage`, `htmlcov/`, `.pytest_cache/`, `.mypy_cache/`, `.ruff_cache/`, `__pycache__/` | what a test run or a tool leaves | `pytest`, Python, `mypy`, `ruff` | ❌ |
| `__DOC__/` | the author's drawer | the author | ❌ |
| `__DOC__/_tools/` | the six tools of the author, scripts and a batch template, in the drawer; a copy in the root has a name that `.gitignore` leaves out | copied by the generator | ❌ |

The rows without a ✅ are in [chapter 5](#5-what-appears-by-itself) and [chapter 6](#6-outside-the-repository).

[▲ Back to top](#-table-of-contents)

---

## 2. Names: one name, three shapes

A library has **one name**, and the name is written in three shapes. The author gives the generator only the first one (`extractor-python`) and the other two follow.

| Shape | Example | Where it is used |
|---|---|---|
| `NAME` | `extractor-python` | `simplibs-<NAME>` is the name on PyPI, on GitHub and of the folder; `pip install simplibs-<NAME>`; `name` in `pyproject.toml`; URLs and badges; the text of the READMEs |
| `IMPORT` | `extractor_python` | the folder `src/simplibs/<IMPORT>/`; `from simplibs.<IMPORT> import …`; `source` and `package-data` in `pyproject.toml`; the command's entry point; `PACKAGE_NAME` in the tests |
| `UPPER` | `EXTRACTOR_PYTHON` | the upper-case form, where a library puts it in front of its error names (`EXTRACTOR_PYTHON_…`) |

*Why two spellings of one name:* a hyphen cannot be part of a Python name, so `import simplibs.extractor-python` is a syntax error; the import needs an underscore.
The distribution (what is installed) keeps the hyphens, because that is how packages are named on PyPI. PyPI treats `-`, `_` and `.` as the same character, so no one is
harmed when someone types the underscore. A fourth shape, `simplibs_extractor_python.egg-info`, is made by setuptools and nobody writes it.

*In the guides:* `<NAME>`, `<IMPORT>` and `<UPPER>` always mean these three shapes (`simplibs-<NAME>`, `simplibs.<IMPORT>`); no other spelling of a placeholder for the name is used.

### The rules of the name

1. `NAME` is made of **lowercase letters, digits and single hyphens**, and begins with a letter.
2. `NAME` has **no underscore and no dot**.
3. `IMPORT` is `NAME` with every hyphen turned into an underscore; `UPPER` is `IMPORT` in upper case.
4. `IMPORT` is **not a Python keyword** (`simplibs-async` would give `simplibs.async`, which cannot be imported).

*Why no underscore in `NAME`:* with a hyphen as the only separator the change from `NAME` to `IMPORT` can be reversed. With both characters allowed, `a_b` and `a-b` would be the same import and two different libraries.

*A prefix of the error names* is a choice made for readability ([7.7 of the code guide](../code/README_GUIDE_CODE.md#77-error_name)); a library that uses one uses the same one in the code, the README and the CHANGELOG.

### Why `src/simplibs/` has no `__init__.py`

`simplibs` is a **namespace shared by every library of the system**: each library only adds its own folder (`simplibs/<IMPORT>/`) to it, and any
combination of libraries can be installed together. A namespace of this kind has no `__init__.py`. If one library brought one, it would claim `simplibs`
for itself, and the imports of the other simplibs libraries would stop working.

[▲ Back to top](#-table-of-contents)

---

## 3. Five kinds of file

Every file around the code is **one of five kinds**. The kind says who writes the content and what can go wrong with it, and so also what is done about it.

| Kind | What it is | Examples | Who fills it in | What can go wrong | What prevents it |
|---|---|---|---|---|---|
| **copy** | the same in every library, byte for byte | `.gitignore`, `.gitattributes`, `tests.yml` | nobody | the copies drift apart | one source, compared with the copy |
| **tokens** | the same except for the name or the year | `LICENSE` | the generator | a typo in the name | the value is derived from one input |
| **fill** | a frame, and the author writes the content | `pyproject.toml`, `CHANGELOG.md`, `README.md`, `__init__.py` | **the author** | a forgotten placeholder goes into the world | the `TODO(simplibs)` marker |
| **empty** | an empty file that only has to exist | `py.typed` | nobody | it is missing | the public API test checks it |
| **made by itself** | a tool makes it, nobody writes it | `.coverage`, `dist/`, `*.egg-info/` | a tool | it is committed by mistake | `.gitignore` |

*Why five and not one rule for all:* a file that is copied needs a different safeguard from one that is filled in. A copy is protected by being identical; a frame by a marker that cannot be missed.

### The rules of a template

1. **The name is the name of the file and `.tmpl` at the end** (`pyproject.toml.tmpl`).
   *Why at the end:* every tool decides by the last extension. A file that ends in `.py` is Python to the editor, to the formatter and to `py_compile`, and a template with `<RuleName>` in it is a syntax error to all of them.
   With `.tmpl` last they leave it alone, and the generator only cuts the ending off. The MANIFEST says where each template goes, because several templates may become files of similar names.
2. **A copy template is identical to the file it makes**, with no header and no comment of its own.
   *Why:* then a check can compare the two byte for byte, and the generator needs no logic. The explanation is in this guide, not in the file.
3. **A token appears in a template only where it is to be replaced.** A comment describes a token in words and does not write it.
   *Why:* the generator replaces every occurrence it finds, also inside a comment. The header of the README template once named the token that stands for the whole About block, and the About block would have ended up in the header.
   The tokens are a closed list: `NAME`, `IMPORT`, `UPPER`, `YEAR`, `ABOUT` ([MANIFEST.toml](../../src/simplibs/guide/templates/MANIFEST.toml)).
4. **A `TODO(simplibs)` stands at the place where the author writes, and a header comment of a template carries one too.**
   *Why:* the header says how to fill in the file, and it must be deleted when the file is finished. With a `TODO(simplibs)` inside, a forgotten header is found by the same search as a forgotten value.
5. **Where the file allows it, the placeholder is a value that does not belong in its place** (a `description` that begins with `TODO(simplibs):`, a `dependencies` entry that is not a package).
   *Why:* a file that looks right but is not finished is worse than one that is visibly unfinished. A value that is wrong in its place is meant to be noticed by the tools that read the file, not only by a person who happens to look.
6. **`TODO(simplibs)` is meant to be gone before a release** (while a file is being filled in it may stand) and **does not stay in the code**: the code guide forbids `TODO` comments in code ([chapter 13.3](../code/README_GUIDE_CODE.md#133-what-the-assistant-returns)).
   The code files of the library that are made from a template (`__init__.py`) lose theirs when they are filled in.

*When a comment stays:* a short explanation after a value that tells **why** it is so (`# 77+ is needed for license = "MIT"`) is part of the file and has no `TODO`.

### An example: one line, three states

```toml
description = "TODO(simplibs): one sentence that says what the reader gets; PyPI shows it under the name, and it ends with a full stop."     # the template
description = "Small, safe steps that turn one text into another: remove, keep, replace and decorate parts of it."                            # filled in
```

### What the generator does, and what stays by hand

`simplibs-guide new` does the steps 1 and 2 for the whole skeleton ([the commands](#the-commands-of-simplibs-guide)); the steps 3 to 5 are the author's. The same steps by hand:

1. Copy the files of [`MANIFEST.toml`](../../src/simplibs/guide/templates/MANIFEST.toml) to the new repository and cut `.tmpl` off the name.
2. Replace the tokens (`@@NAME@@`, `@@IMPORT@@`, `@@YEAR@@`, and in the README `@@UPPER@@` and `@@ABOUT@@`) with the name, the import name, the year, the upper-case name and the content of `ABOUT_SIMPLIBS.md`.
3. Fill in everything marked `TODO(simplibs)` and every `<PLACEHOLDER>` of the README.
4. Search the whole repository for `TODO(simplibs)` (in PyCharm *Find in Files*, `Ctrl+Shift+F`; in a terminal `grep -rn "TODO(simplibs)" .`) until nothing is found.
5. Run the tests ([tests guide](../tests/README_GUIDE_TESTS.md)).

[▲ Back to top](#-table-of-contents)

---

## 4. File by file

Every file has the same card: **its kind** ([chapter 3](#3-five-kinds-of-file)), **its template**, **what to do** and **why**. The order is the order of work: first the files that need no thinking, then those that do.

### 4.1 `.gitignore`

| | |
|---|---|
| Kind | copy |
| Template | [`.gitignore.tmpl`](../../src/simplibs/guide/templates/files/.gitignore.tmpl) |
| Becomes | `.gitignore` in the root |

**The rule:** one file, the same in every library. *Why:* what has to stay out of the repository comes from the tools (Python, pytest, the build, PyCharm), not from the library. A library with a list of its own either has a reason, which is written down, or has a mistake.

| Lines | What they keep out | Why |
|---|---|---|
| `.venv/`, `venv/` | the virtual environment | every machine makes its own, and it is large |
| `/__DOC__/` | the author's drawer, in the root only | working files and drafts never belong to the library ([chapter 6](#6-outside-the-repository)); the slash keeps the line to the root, because a library may have a package of that name |
| `_old/` | a backup of a folder while working, at any depth | the older backups lie inside it; never committed ([chapter 6](#6-outside-the-repository)) |
| `/_create_files.py`, `/_create_files_test.txt`, `/_create_code_zip.py`, `/_fix_line_endings.py`, `/_create_batch.py`, `/_create_bare_batch.py` | the tools of `__DOC__/_tools/`, when the author copies one into the root | each by its **whole name**, so that a file of the library that only starts like one of them is not left out ([chapter 6](#6-outside-the-repository)) |
| `/*_batch.txt` | the batches that the tools make, in the root | `<folder name>_batch.txt`, `<folder name>_bare_batch.txt` and `_create_files_batch.txt` hold the whole code; the root only |
| `**/__pycache__/`, `*.pyc`, `*.pyo`, `*.pyd` | compiled Python | it depends on the machine and the version, and Python makes it again |
| `/dist/`, `/build/`, `*.egg-info/`, `*.whl` | what a build leaves | it is made from the repository, so it is not part of it; the slash keeps `dist` and `build` to the root, because a library may have a package of that name |
| `*.zip` | the code zip made by the packing script | it is a copy of the code, and a copy committed beside the code goes out of date |
| `.idea/` | the settings of PyCharm | they belong to one person |
| `.pytest_cache/` | the cache of pytest | the next run makes it again |
| `.mypy_cache/`, `.ruff_cache/`, `node_modules/` | the caches of the type checker and the linter, and the packages of a Node tool | the next run or install makes them again |
| `.coverage`, `.coverage.*`, `htmlcov/` | the results of a coverage run | `.coverage` is the file of the last run, `.coverage.*` what parallel runs leave |
| `.DS_Store`, `Thumbs.db` | what macOS and Windows put into folders | it is not the library's |
| `.env` | local settings | it may hold secrets |

Two things worth knowing:

* **A new ignore line does not remove a file git already tracks.** A `.coverage` that was committed once stays in the repository until `git rm --cached .coverage` removes it from the tracking.
* **A line can be turned off on purpose, but not in this file.** The `.gitignore` is a copy, so a changed one is reported by `check` as `file-differs`. A library that really contains a zip file puts a `.gitignore` of its own into the folder of that zip, with the line `!*.zip` and the reason in a comment; it wins over the line of the root for that folder only. `simplibs-guide` does so in `docs/zips/` ([the sets](../zips/README_ZIPS.md)).

[▲ Back to top](#-table-of-contents)

### 4.2 `.gitattributes`

| | |
|---|---|
| Kind | copy |
| Template | [`.gitattributes.tmpl`](../../src/simplibs/guide/templates/files/.gitattributes.tmpl) |
| Becomes | `.gitattributes` in the root |

**What it is:** a file that tells git **how to treat certain files**. It looks like `.gitignore`: a pattern and then the attributes. The first line of ours is

```
* text=auto eol=lf
```

It means: git decides itself which files are text, keeps them with LF line endings in the repository, and **checks them out with LF on every system, Windows included**. The next lines (`*.zip binary` and two others) name files that are never read as text.

**The rule:** every library has it, identical. *Why:* the author works on Windows, and the CI runs on Windows too. How git converts line endings there is a setting of the machine (`core.autocrlf`), not of the repository, so the same commit can arrive as different bytes on different machines. A test that compares an exact text or exact bytes (the libraries `file`, `text` and `extractor` have line endings as their subject) would then pass on one system and fail on another.
The `.gitattributes` file travels with the repository and wins over the setting of the machine. It also matches the scripts, which write LF only.

Worth knowing:

* **It works from the commit on.** The files already in a repository keep their endings until `git add --renormalize .` is run and the result is committed; the `.gitignore` and `LICENSE` of the older libraries still have CRLF. Do it as a commit of its own (`chore: normalize line endings`), because it touches every changed file and would drown a real change.
* **It does not rewrite the working folder.** Git converts the line endings when a file is committed and when it is written out (a checkout, a clone); the files that already lie on your disk keep their endings until then. A file made by an editor on Windows may still have CRLF on the disk while the repository holds LF, and that is how it is meant to be. The script `_fix_line_endings.py` ([the working files](#the-working-files)) turns CRLF into LF in a folder, when you want the disk to agree.
* **A file that must keep CRLF** (a Windows `.bat` or `.cmd`) gets its own line, `*.bat text eol=crlf`. No library has one now.

[▲ Back to top](#-table-of-contents)

### 4.3 `LICENSE`

| | |
|---|---|
| Kind | tokens |
| Template | [`LICENSE.tmpl`](../../src/simplibs/guide/templates/files/LICENSE.tmpl) |
| Becomes | `LICENSE` in the root |

**What it is:** the MIT licence. The text is the same in every library; the only thing that changes is the year in the line `Copyright (c) @@YEAR@@ Dalibor Sova (Sudip2708)`.

**The rule:** the year is **the year of the first release** and is not changed afterwards. *Why:* it says when the work was first published; a new number every January would be a new commit in every library for no new information. This is the author's rule, not legal advice.

* The generator fills in the year it **runs** in. If the first release is in a later year, change the number by hand. The check before the upload compares the year with the year of the oldest (last) section of `CHANGELOG.md` and reports a difference; it changes nothing, and a difference you meant is yours to keep.
* `license = "MIT"` in `pyproject.toml` and the licence badge of the README say the same as this file ([chapter 7](#7-the-same-fact-in-several-places)).

[▲ Back to top](#-table-of-contents)

### 4.4 `tests.yml` and the tests badge

| | |
|---|---|
| Kind | copy |
| Template | [`tests.yml.tmpl`](../../src/simplibs/guide/templates/files/tests.yml.tmpl) |
| Becomes | `.github/workflows/tests.yml` |

**What it is:** the GitHub Actions workflow that runs the tests on three systems and four Python versions (12 jobs) at every push to `main`, every pull request and on request. Every part of it and its reason is in the [tests guide](../tests/sections/section_testing_setup.md#ci-testsyml); this guide only says what makes it a copy.

**The rule:** the file is **the same in every library, with no name in it.** *Why:* the command is `pytest --cov` with nothing after it. What is measured (`source`), that branches count and the floor (`fail_under`) are in `pyproject.toml`, which is the one place that knows the name. A file with no name in it needs no filling in and cannot be filled in wrongly.

* **The file name is part of the `tests` badge.** The badge in the README points at `.../actions/workflows/tests.yml/badge.svg`, so a renamed file means a broken badge. The badge is added in the same change as the workflow; otherwise it shows a broken image ([main README guide](../readme/README_GUIDE_MAIN_README.md#2-four-badges-in-this-order-exactly)).
* **A badge that says *no status*** means that the workflow has not run on `main` yet, or that the file is not called `tests.yml`. Push the workflow first and look at the badge after the first run.
* **The matrix and the Python version are one decision.** When the matrix gains or loses a Python, `requires-python`, the classifiers, the Python badge of the README and its *Installation* sentence change **in the same commit** ([chapter 7](#7-the-same-fact-in-several-places)).
* **The versions of the actions** (`actions/checkout`, `actions/setup-python`) go out of date. The tests guide says when the current ones were last looked up; look them up again when you copy the template.

### 4.5 `pyproject.toml`

| | |
|---|---|
| Kind | fill |
| Template | [`pyproject.toml.tmpl`](../../src/simplibs/guide/templates/files/pyproject.toml.tmpl) |
| Becomes | `pyproject.toml` in the root |

**What it is:** the one file that says **who the package is** (name, version, description, dependencies), **how it is built** and **how it is tested**. pip, setuptools, pytest and coverage all read it, so a wrong value here is wrong everywhere. It is also the only place that knows the name for the tools: `tests.yml` leaves the name to it.

**The rule:** one frame, the same in every library. Only **five places** are written by the author; everything else is fixed or follows from the name.

| Section | What it holds | Who |
|---|---|---|
| `[build-system]` | the tool that builds the package | fixed |
| `[project]`: `name`, `version`, `readme`, `license`, `requires-python` | the identity | derived or fixed |
| `[project]`: `description`, `keywords`, the `Topic` classifiers, `dependencies` | what the library is | **the author** |
| `[[project.authors]]` | the author | fixed |
| `[project.urls]` | the four links | derived from `NAME` |
| `[project.scripts]` | the command of the library | **the author**, only if there is one |
| `[project.optional-dependencies]` | the `dev` extra | fixed |
| `[tool.pytest…]`, `[tool.coverage…]` | the test settings ([tests guide](../tests/sections/section_testing_setup.md#pyprojecttoml)) | fixed; `source` derived from `IMPORT` |
| `[tool.setuptools…]` | where the code is, and that `py.typed` goes into the wheel | fixed; `package-data` derived from `IMPORT` |

### The fixed and the derived values: why they are what they are

| Key | Value | Why |
|---|---|---|
| `requires` | `setuptools>=77.0.3` | version 77 is the first that understands `license = "MIT"` as a licence name (SPDX) and not as a file |
| `name` | `simplibs-@@NAME@@` | the name of the package on PyPI ([chapter 2](#2-names-one-name-three-shapes)) |
| `version` | `0.1.0` for the first release | the same number as the heading of the release in `CHANGELOG.md` |
| `readme` | `README.md` | PyPI shows it as the page of the package; that is why every link in it is a full internet address ([main README guide](../readme/README_GUIDE_MAIN_README.md#1-every-link-is-a-full-internet-address)) |
| `license` | `MIT` | the same as the file `LICENSE` and the licence badge |
| `requires-python` | `>=3.11` | the oldest Python the tests run on; it agrees with the matrix of `tests.yml`, the classifiers and the Python badge |
| `Development Status` | `3 - Alpha` | every `0.x` is Alpha; from 1.0.0 on `5 - Production/Stable` |
| `Typing :: Typed` | always present | it tells type checkers that the package ships its types; [`py.typed`](#48-srcsimplibsimport) is the other half |
| `package-data` | `py.typed` | **without this section the marker file is not in the wheel**, and type checkers ignore the package |

### The five places the author fills in

1. **`description`:** one sentence that says **what the reader gets**, and ends with a full stop. *Why:* PyPI shows it under the name, in the search results, so it is the first thing a stranger reads.
2. **`keywords`:** five to ten words a person would search for, the topic first, then the three that every library has: `simplibs`, `simplibs-<NAME>` and `developer-tools`. *Why:* the first words bring a person who looks for the topic, the last three let anyone find the whole family.
3. **`classifiers` (the `Topic` lines):** one or two that fit. Everything else in the list is fixed. *Why:* PyPI refuses an upload with a classifier it does not know, so a made-up one is stopped at the door. `Environment :: Console` is added by a library that has a command.
4. **`dependencies`:** one line per package the library **imports at run time**, with a comment saying what it is used for. Details below.
5. **`[project.scripts]`:** only a library with a command. The entry point is `simplibs-<NAME> = "simplibs.<IMPORT>.cli:run_cli"`, and the function returns the exit code.

### `dependencies`

```toml
dependencies = [
    "simplibs-exception>=1.3.0",                  # structured cards (ParamError, StateError, AccessError)
    "simplibs-validate>=1.1.0",                   # @validate_call on the public functions
]
```

* **The lower bound of a `simplibs-*` library is preferably its newest release at the time of the release.** The libraries are released
  together, and a bound that nobody tests only pretends to be supported. A lower bound, and the bound of a library from
  outside, is fine when it was really tried (`uv pip install --resolution lowest-direct`, a job that may stay a local step).
* **Only a lower bound, no upper one** (`>=`, usually not `<`). *Why:* an upper bound would stop an installation the day a dependency is released again, and the libraries of one family are meant to be installed together in their latest versions. *When not:* a dependency known to break with a newer major version may get an upper bound, with a comment that says why and a line in the CHANGELOG.
* **Only what the library imports at run time.** The tools of the tests are in the `dev` extra, not here.
* **The same list stands in three places**, in the same order and with the same sentence: here, in the README (*Installation*) and in the CHANGELOG (*Dependencies*) ([chapter 7](#7-the-same-fact-in-several-places)).
* **A library with no dependency** has `dependencies = []`, and the sentence in *Installation* says so.

### From a frame to a file

```toml
dependencies = [
    "TODO(simplibs): one line per runtime dependency, like simplibs-exception>=<version>, with a comment saying what it is used for",
]
```

is, after the author has done the thinking, the block above. If the `TODO` stays, the line is not a package, and that is what is meant to happen ([chapter 3](#3-five-kinds-of-file), rule 5).

[▲ Back to top](#-table-of-contents)

### 4.6 `CHANGELOG.md`

| | |
|---|---|
| Kind | fill |
| Template | [`CHANGELOG.md.tmpl`](../../src/simplibs/guide/templates/files/CHANGELOG.md.tmpl) |
| Becomes | `CHANGELOG.md` in the root |

**What it is:** the history of the library, one section per release. It follows [Keep a Changelog](https://keepachangelog.com/) and [Semantic Versioning](https://semver.org/). The section of a release is also **the text of its GitHub Release**, which is copied from here, so it is written for a reader who knows nothing else.

**The rule:** the frame and the legend are fixed, the content is written by the author, and **the sub-headings of a release come from one vocabulary.**

| Part | Kind | What it is |
|---|---|---|
| the opening paragraph and the legend at the end | fixed | the same in every library, copied |
| `## [x.y.z] - YYYY-MM-DD` | filled in | the version (the same as `version` in `pyproject.toml`) and the date of the release |
| `#### <domain>` sections | **the author** | one per area of the library, named after the folder that holds it |
| `#### Exceptions`, `Typing`, `Documentation`, `Tests & CI`, `Dependencies` | fixed names, in this order | the same five at the end of every first release |

*Why a fixed vocabulary:* a reader who knows where *Dependencies* is in one changelog knows it in all of them, and a script can check that the five are there. The names of the domains stay free, because the library decides what its areas are.

### The rules of the lines

1. **One bullet is one line.** The line is not broken at 80 characters. *Why:* one idea per line makes a change visible in a diff and a name findable by a search.
2. **A public name is in backticks with its signature,** then a dash and what it does: `` `is_interactive()` — whether both standard input and standard output are terminals ``. *Why:* the reader sees the call and the meaning at once.
3. **The newest release is at the top.** A later release is a new `## [x.y.z] - date` section **above** the old one, with the types of the [legend](#the-legend) as `###` headings (🔄 Changed, ✨ Added, 🐛 Fixed, 📋 Improved, ⚠️ Deprecated, 🗑️ Removed). Only what changed is written, and the five sections of the first release are not repeated. A change that breaks a user's code is a bullet under 🔄 Changed that begins with `**Breaking:**`, with a migration note in the README (*Installation*); renamed error names go there too, with the full list of the current ones.
4. **A guidance comment is written as `<!-- TODO(simplibs): … -->`.** *Why:* a comment of the template that stays behind in a released changelog has happened; with a `TODO` inside, the search finds it ([chapter 3](#3-five-kinds-of-file)).

### The five fixed sections

| Section | What it says | Where the same list stands |
|---|---|---|
| **Exceptions** | whether the library has exceptions of its own, otherwise which ones of `simplibs-exception` it raises; then `Error names:` with **every name from the code, no more and no less** | the README, *Exceptions* |
| **Typing** | the `py.typed` marker and that it is in the wheel (the sentence is the same in every library) | `pyproject.toml`, `package-data` |
| **Documentation** | the main README and the names of the helper READMEs | `docs/` |
| **Tests & CI** | 100 % coverage, the workflow with its systems and Pythons, the `dev` extra | `tests.yml`, `pyproject.toml` |
| **Dependencies** | one bullet per runtime dependency, in the order of `pyproject.toml`, with what it is used for | `pyproject.toml`, the README, *Installation* |

The lists that stand in several places are the reason for [chapter 7](#7-the-same-fact-in-several-places).

### A library that already has releases

A library that had releases before it was brought into the form of this guide (the step from `0.x` to `1.0.0`, for example) writes that release like any later one: a new section above the old ones, only what changed, and the five fixed sections are not repeated. A real change in those areas is an ordinary entry: a `py.typed` marker that was not there before is *Added*, a new dependency is *Added*, a rename of a public name is *Changed*. What the library contains today is told by the main README, not by the CHANGELOG. *Why:* the CHANGELOG is the record of how the library developed, and the reader of an older version wants to know what is different; a copy of the whole state would hide that. *When not:* when no earlier version was ever public, the first public release is a first release and has the full form.

### The legend

The legend at the end explains the six emoji of the headings and is **a copy**: it is the same in every library. *When not:* the older changelogs wrap its lines and some use other section names (*Package Layout*, *Quality Assurance*); they are brought in line when each is next touched.

[▲ Back to top](#-table-of-contents)

### 4.7 `README.md`

| | |
|---|---|
| Kind | fill |
| Template | [`README_MAIN.md.tmpl`](../../src/simplibs/guide/templates/files/README_MAIN.md.tmpl) |
| Becomes | `README.md` in the root |

**What it is:** the front page of the repository and the page of the package on PyPI. **What it contains and how it is written is the job of the [main README guide](../readme/README_GUIDE_MAIN_README.md).** This guide only says what happens to the file when a library starts.

| What | Who |
|---|---|
| the name in the badges, links and snippets (`@@NAME@@`, `@@IMPORT@@`), the prefix of the names (`@@UPPER@@`) | the generator |
| the closing block *About simplibs* (`@@ABOUT@@`) | the generator: the whole of `ABOUT_SIMPLIBS.md`, unchanged ([rule 3](../readme/README_GUIDE_MAIN_README.md#3-the-about-block-is-pasted-never-rewritten) of the main README guide) |
| every `<PLACEHOLDER>`, the OPTIONAL blocks, the comments | **the author** |

*Why the About block is a copy:* it is the same sentence in every library, so it has **one source**, and a change is made once.

**What a finished README must agree with** (details in [chapter 7](#7-the-same-fact-in-several-places)): the four badges ([4.4](#44-testsyml-and-the-tests-badge)), the Python version, the list of dependencies in *Installation*, the table of the error names, and the helper READMEs it links.

**Finding what is left:** the generated file has **one** `TODO(simplibs)`, in the header, because the placeholders of a README are written as `<…>` ([chapter 0](#0-how-to-read-this-guide)). Delete the header, then search the README for `<!--` (no comment may stay) and read it once for any `<` that is not code. A check that does it for you is planned ([chapter 8](#8-checklists)).

[▲ Back to top](#-table-of-contents)

### 4.8 `src/simplibs/<IMPORT>/`

| | |
|---|---|
| Kind | the folder: made by the generator; `__init__.py`: fill; `py.typed`: empty |
| Template | [`__init__.py.tmpl`](../../src/simplibs/guide/templates/files/__init__.py.tmpl); `py.typed` has none, it is empty |
| Becomes | `src/simplibs/<IMPORT>/__init__.py` and `src/simplibs/<IMPORT>/py.typed` |

**What lies directly in the folder:**

| Item | Kind | What it is |
|---|---|---|
| `__init__.py` | fill | the root of the library: what leaves it |
| `py.typed` | empty | the marker "this package is typed" |
| `__main__.py` | optional | only where `python -m simplibs.<IMPORT>` runs something |
| the folders and files of the code | **the author** | everything in the [code guide](../code/README_GUIDE_CODE.md) |

**The rule:** the folder is named `IMPORT` and lies in `src/simplibs/` ([chapter 2](#2-names-one-name-three-shapes)), and **the code lives under `src/`.** *Why:* nothing in the root of the repository can then be imported by accident; the tests reach the code the way a user does, through the package.

### `__init__.py`

The template is the root variant of the [code guide](../code/README_GUIDE_CODE.md): the imports of what leaves the library, `__all__` with the same names, and `_DESIGN_NOTES` as **the last statement** of the file (the architecture test checks it). The generated file has an empty `__all__` and a `TODO(simplibs)` in every place the author writes, so it is valid Python from the first minute and the tests can run on a library that has no code yet.

### `py.typed`

An **empty file next to the library's `__init__.py`**, inside `src/simplibs/<IMPORT>/`. One level up, in `src/simplibs/`, it describes no package of the library; that mistake has happened.

*Why it is in every library:* every library has full annotations, and the marker is a promise to the type checkers of the people who use it. A library whose annotations are not complete does not give the promise until they are.

The marker works only when **three things** agree:

| Where | What | Checked by |
|---|---|---|
| the file | `src/simplibs/<IMPORT>/py.typed` | `test_public_api.py` ([tests guide](../tests/sections/section_testing_setup.md#pytyped)) |
| `pyproject.toml` | `package-data` lists it ([4.5](#45-pyprojecttoml)) | the built wheel: `python -m build`, then `python -m zipfile -l dist/*.whl` and look for `py.typed` |
| `pyproject.toml` | the classifier `Typing :: Typed` | the search of PyPI; it is the public side of the promise |

[▲ Back to top](#-table-of-contents)

### 4.9 `tests/`

| | |
|---|---|
| Kind | the file `test_public_api.py`: tokens (from the tests guide); the rest: the author |
| Template | [`test_public_api.py.tmpl`](../../src/simplibs/guide/templates/files/test_public_api.py.tmpl) |
| Becomes | `tests/test_public_api.py` |

**What the tests are and how they are written** is the whole [tests guide](../tests/README_GUIDE_TESTS.md); the folder mirrors `src/simplibs/<IMPORT>/`. This guide says only what the start of a library contains.

**The rule:** a new library starts with **one test, `test_public_api.py`**, and the others are added when there is something to test.

| File | When it appears | Why not earlier |
|---|---|---|
| `test_public_api.py` | with the skeleton | it passes while `__all__` is empty, so the first test run is green, and it fails the moment a name enters `__all__` without being listed |
| `test_architecture.py` | when the library has more than one source file | its first check wants more than the `__init__.py` to look at |
| `conftest.py` | only if some test needs what several files share | an empty `conftest.py` is not needed ([tests guide](../tests/sections/section_testing_setup.md#conftestpy)) |

`test_architecture.py` reads the sources with `ast` and checks the layout of the library: the general part (names, design
notes, the mirror of `src/` in `tests/`) is always on, and the layer check is filled in only where the folders are layers.
What it checks and how it is written is in the [tests guide](../tests/README_GUIDE_TESTS.md).

`tests/` has no `__init__.py` (the reason is in the tests guide). With `fail_under = 100` the skeleton keeps 100 %: its only code is the `__init__.py`, which runs when it is imported.

[▲ Back to top](#-table-of-contents)

### 4.10 `docs/`

| | |
|---|---|
| Kind | the author |
| Template | the [helper README guide](../readme/README_GUIDE_HELPER_READMES.md) has them |
| Becomes | `docs/README_<DOMAIN>.md` |

**What it is:** the helper READMEs: one detailed reference per area of the library, which the main README links.

**The rule:** `docs/` **is part of the skeleton**: the generator makes the folder, and the first helper README is its first file, because git does not keep an empty folder. *Why in the skeleton:* the helper READMEs live there from the first day, so every library has the folder in the same place. *Why no placeholder file in it:* the helper READMEs describe code and are written from the code; a frame would only be something to delete.

* The names are `README_<DOMAIN>.md`, preferably without the name of the library ([the helper guide](../readme/README_GUIDE_HELPER_READMES.md#names)).
* The folders of `docs/` follow the domains of the code: the files of a sub-package lie in a sub-folder of the same name (`docs/logic/` for `logic/`). The one exception is the library of the guides, where `docs/` also holds the guides: its helper READMEs lie in `docs/src/` and `docs/src/logic/`, and their link back to the main README has one `../` more ([the helper guide](../readme/README_GUIDE_HELPER_READMES.md#the-mirror-principle)).
* Every link from the main README to a helper README is a full internet address ([main README guide](../readme/README_GUIDE_MAIN_README.md#1-every-link-is-a-full-internet-address)).

[▲ Back to top](#-table-of-contents)

---

## 5. What appears by itself

Some things lie in the folder of a library, or in the repository tree, that **nobody writes and nobody commits**. A tool makes them. They are in the repository table of [chapter 1](#1-the-repository-at-a-glance) as ❌, and this chapter says **who makes each, when, and whether it can be deleted**, so that a reader who sees `dist/` in the folder knows that it belongs there.

*Why this chapter exists:* a folder with unknown things in it is a folder you are afraid to clean. When every such thing has a name, a maker and a verdict, nothing is mysterious and nothing is committed by mistake.

| Item | Who makes it, and when | Can it be deleted? | Why git leaves it out |
|---|---|---|---|
| `.git/` | `git init`; it holds the whole history | **never**: it *is* the repository | git does not track its own folder, so no ignore line is needed |
| `.venv/` | PyCharm when the project interpreter is set, or `python -m venv .venv` | yes; `pip install -e ".[dev]"` makes the working environment again | large, and every machine makes its own |
| `.idea/` | PyCharm | yes; the editor writes it again | the settings of one person |
| `__pycache__/`, `*.pyc` | Python, on every import | yes | compiled for one machine and one version |
| `.pytest_cache/` | pytest, on every run | yes | the next run makes it again |
| `.mypy_cache/`, `.ruff_cache/` | the type checker and the linter, on every run | yes | the next run makes them again |
| `node_modules/` | a Node tool, at its install (a library that builds its documentation with one) | yes; the install makes it again | made from the lock file, so it is not part of the repository |
| `.coverage` | `pytest --cov`, at the end of a run | yes | the data of the last run |
| `.coverage.*` | parallel coverage runs | yes | the same |
| `htmlcov/` | only when someone asks for an HTML report (`--cov-report=html`); the CI of the template does not | yes | a report, not a source |
| `dist/` | `python -m build`: the wheel and the sdist that are uploaded | yes, and it is cleaned **before** each build so that an old file is not uploaded again | made from the repository, so it is not part of it |
| `build/` | the same build | yes | the same |
| `*.egg-info/` (`src/simplibs_<IMPORT>.egg-info`) | setuptools, at a build or at `pip install -e .` | yes; if something stops importing afterwards, run `pip install -e ".[dev]"` again | metadata that the install makes |

**The rule:** nothing in this table is written by hand, and nothing is committed. All of it except `.git/` is on the lines of the [`.gitignore`](#41-gitignore).

**If you see one of them in `git status`,** the `.gitignore` is missing or incomplete, or the file was committed once and is still tracked. An ignore line does not remove a tracked file; `git rm --cached <file>` does.

[▲ Back to top](#-table-of-contents)

---

## 6. Outside the repository

The author keeps things **beside the code** that do not belong to the library: notes, the starting material, old versions of a file, the scripts that help to write it. They are not part of the repository, and **none of them is committed** ([chapter 1](#1-the-repository-at-a-glance)).

### The drawer: `__DOC__/`

`__DOC__/` is the author's drawer for everything that is kept near the code and is not part of it. It is on the first lines of every `.gitignore`, so git never sees it.

* **What goes in:** the material a library was written from, old versions of code, the working files of the next section, anything that is not to be deleted.
* **What the guide does not say:** what is in it, and how it is sorted. It is private, and nothing in the guide or in a command depends on it; the one thing the generator puts there is the folder `__DOC__/_tools/` with the six tools of the author ([the working files](#the-working-files)).
* **Only the one in the root.** `__DOC__/` means the folder in the root of the library: the line in `.gitignore` is `/__DOC__/`, and the packing and the checks leave out that one only. A folder of the same name deeper in the tree is a part of the library, as a package `build` would be.
* **`_old/`, a copy while working.** The author keeps the copy of a folder or a file there while it is rewritten, and older copies lie inside it. The name is **exact** and counts at any depth: git, the packing, the checks and pytest leave it out (the generated `test_architecture.py` and the generated pytest section skip it). A forgotten `_old2` is not left out on purpose: the checks find it, loudly, instead of leaving it out in silence.
* **Only `__DOC__/` is a drawer.** An older `.gitignore` may still have the line `__NEW__/`, from a second drawer that is no longer used; the current copy of the template does not, and a library gets it when it is next touched.

*Why a drawer and not a delete:* a thing that is not needed now may be needed later, and a place that git ignores costs nothing. A root that is empty of it is what [chapter 1](#1-the-repository-at-a-glance) asks for.

### The working files

| File | What it is | While it is used | At upload |
|---|---|---|---|
| `_create_files_batch.txt` | many files in one text, split by lines `# >>> path`; the template holds a trial entry that makes `_create_files_test.txt` | in `__DOC__/_tools/`, next to the script that unpacks it | stays there |
| `_create_files.py` (or `simplibs-guide create-files`) | creates the files of a batch | `__DOC__/_tools/` | the same |
| an apply script (`apply_<topic>_<N>.py`) | one correction of existing files | in the root; it runs once | `__DOC__/` |
| `_create_code_zip.py` (or `simplibs-guide zip`) | packs a folder into a zip without what git leaves out, to be handed over | `__DOC__/_tools/`, or a copy in the folder it packs | `__DOC__/_tools/` |
| `_create_batch.py` (or `simplibs-guide create-batch`) | packs the text files of a folder into one batch, the reverse of `_create_files.py` | `__DOC__/_tools/`, or a copy in the folder it packs | `__DOC__/_tools/` |
| `_create_bare_batch.py` (or `simplibs-guide create-bare-batch`) | packs only the Python code of a folder, without comments, docstrings and design notes, to be **read**, never to make files from | `__DOC__/_tools/`, or a copy in the folder it packs | `__DOC__/_tools/` |
| `_fix_line_endings.py` | turns CRLF into LF in every text file of a folder; only `\r\n` changes | `__DOC__/_tools/`, or a copy in the folder it fixes | `__DOC__/_tools/` |

*Why they are working files and not part of the library:* they serve **the writing**, not the reader; a user of the library has no use for them, and a copy kept in every repository would drift apart.

The generator makes the folders `__DOC__/` and `__DOC__/_tools/` for a new library and puts the six tools of the table into the second one (all but the apply script, which is written for one correction). **None of them lies in the root.** The `.gitignore` names each tool by its whole name and leaves out `/*_batch.txt`, so a copy that the author puts in the root for a session, or a batch that a tool writes there, is not committed by mistake. *Why not in the root:* the [repository table](#1-the-repository-at-a-glance) asks for a root of ten items, and the tools have a folder of their own. What else lies in `__DOC__/_tools/` is the author's, and the guide says only that the six are there.

### Two kinds of tools

A job of the author can be done in two ways, and the two are kept apart on purpose.

* **A command** (`simplibs-guide <command>`) lives completely in `src/` of `simplibs-guide` and never touches `__DOC__`: for a command that folder does not exist. It is there after `pip install`, in any folder, and it works on the folder it is given.
* **A script of `__DOC__/_tools/`** is a complete copy of the same logic in **one file** that needs only the standard library: copy it anywhere, open it, run it, delete it. When it lies in `__DOC__/_tools/`, the folder it works on is the library two folders up; anywhere else it is the folder where the script lies. What a script writes lies **next to the script**.

The code is the same job in two places, written out twice on purpose, and a command and its script make the same result, byte for byte.

*Why two:* a script needs no installation and no command to type, so there is nothing to mistype and the least to keep in mind: open the file, run it, find the result beside it. That suits a person who does not want to use a terminal. The command is for the moment when there is a terminal and the library is installed, and for the instructions to an assistant.

A library can also keep **a script of its own** beside what it makes, outside `__DOC__`. `simplibs-guide` does so in `docs/zips/`: `_create_guide_sets.py` makes the sets of the guide ([the sets](../zips/README_ZIPS.md)). It is committed, it is one file with only the standard library, and what it makes lies next to it. It is not a tool of the generator: `simplibs-guide new` does not copy it into another library.

### The commands of `simplibs-guide`

The tools of this chapter and of chapter 8 are also commands of `simplibs-guide`, all but `_fix_line_endings.py` (the reference is in [the helper README of the commands](../src/README_GUIDE_CLI.md)):

| Command | What it does |
|---|---|
| [`new`](../src/README_GUIDE_CLI.md#new) | makes the skeleton of a new library from `MANIFEST.toml` ([chapter 3](#3-five-kinds-of-file)): copies, derives the tokens, leaves the files to fill in; a file that exists is skipped unless `--force` is given, and `--dry-run` shows what would happen |
| [`check`](../src/README_GUIDE_CLI.md#check) | checks the folder against the lists of [chapter 8](#8-checklists): the files exist, the copies are identical, no token or `TODO(simplibs)` is left, the versions agree |
| [`zip`](../src/README_GUIDE_CLI.md#zip) | packs the folder into a zip without what git leaves out, for a hand-over (the job of `_create_code_zip.py`) |
| [`create-files`](../src/README_GUIDE_CLI.md#create-files) | unpacks a batch (lines `# >>> path`) into files in a folder (the job of `_create_files.py`); the batch is always named |
| [`create-batch`](../src/README_GUIDE_CLI.md#create-batch) | packs the text files of a folder into one batch, the reverse of `create-files` (the job of `_create_batch.py`) |
| [`create-bare-batch`](../src/README_GUIDE_CLI.md#create-bare-batch) | packs the Python code of a folder without comments, docstrings and design notes, to be read (the job of `_create_bare_batch.py`) |

A zip goes **from the author to the assistant**, as a hand-over; the assistant does not return one ([what a reply delivers](../collaboration/README_GUIDE_COLLABORATION.md#what-a-reply-delivers)).

### What never goes into the folder at all

**Secrets:** access tokens, recovery codes, passwords. They do not belong in a project folder, not even in `__DOC__/`. *Why:* the folder is packed and handed over (a zip, a backup, a conversation with an assistant), and an ignored folder is still inside it. They belong in a password manager.

[▲ Back to top](#-table-of-contents)

---

## 7. The same fact in several places

A fact about a library is often written **in more than one file**: the Python version stands in five places, the dependencies in four, the error names in five. Nothing keeps those places equal except the author, and a place that is forgotten gives no sign. This chapter lists the facts and says **where each one is decided and where else it stands**.

*Why it matters:* the places drift apart silently. A reader who finds `3.13` in one file and `3.14` in another does not know which is true, and neither does a check. It has already happened in a small way: the matrix of the `tests.yml` template gained Python 3.14 while the classifiers of the libraries stop at 3.13.

**The rule:** a fact is **decided in one place**, and every other place is derived from it (by the generator) or compared with it (by a check). When the fact changes, the source is changed first and **every other place in the same commit**.

### The facts

| Fact | Decided in | Also stands in | What must agree |
|---|---|---|---|
| **The Python versions** | `requires-python` (the lowest) and the matrix of `tests.yml` (the others) | the `Programming Language :: Python :: 3.x` classifiers; the Python badge (`3.11%2B`); the sentence *Requires Python …* in *Installation* | the lowest version is the same in `requires-python`, the badge and *Installation*; the classifiers list **every** version of the matrix |
| **The name** | the name of the repository (`NAME`) | `name`, the four URLs, `source`, `package-data` and the entry point in `pyproject.toml`; the folder `src/simplibs/<IMPORT>/`; the badges, links and snippets of the README; `PACKAGE_NAME` in the tests; the names of the helper READMEs and, where used, the prefix of the error names | each shape comes from the one name ([chapter 2](#2-names-one-name-three-shapes)) |
| **The version** | `version` in `pyproject.toml` | the top heading `## [x.y.z]` of `CHANGELOG.md`; the git tag `vx.y.z`; the title of the GitHub Release | the same number (the PyPI badge reads it from PyPI and holds no number) |
| **The dependencies** | `dependencies` in `pyproject.toml` | the README, *Installation* and *Related libraries*; the *Dependencies* section of the release in `CHANGELOG.md` | the same packages, **in the same order**, with the same sentence of what each is used for; *Related libraries* may list more, but should not list fewer |
| **The error names** | the code (the raisers) | the *Exceptions* table of the README; the helper READMEs; the `Error names:` line of the CHANGELOG; the tests, which assert `error_name` | the same set: **every name in the code, no more and no less**, in one style |
| **The licence** | the file `LICENSE` | `license = "MIT"`; the Licence badge; the About block | MIT everywhere; the year only in `LICENSE` |
| **The public names** 🟡 | `__all__` of the root | `test_public_api.py`; the quick reference of the README; the helper READMEs; the CHANGELOG | what is public is also tested and documented |
| **The helper READMEs** | the files in `docs/` | the links in the main README; the *Documentation* bullet of the CHANGELOG | every file is linked, and every link leads to a file |
| **The typing marker** | the file `py.typed` | `package-data`; the classifier `Typing :: Typed`; the built wheel | all four ([4.8](#48-srcsimplibsimport)) |
| **The tests badge** | the file `.github/workflows/tests.yml` | the address of the badge in the README | the file name in the address ([4.4](#44-testsyml-and-the-tests-badge)) |

### Two things to know

* **The CHANGELOG is history.** What it says about the Python versions, the dependencies and the error names is true **for the release it describes**, and is not changed when the library changes later. It is compared with the code only at its own release, and the newest release is the one that must agree with the files as they are now.
* **Derived and checked are two different safeguards.** The generator **derives** what follows from the name or the date (the name in its shapes, the year), so it cannot be typed wrongly. What the author decides (the versions, the dependencies, the error names) can only be **checked**, because two places written by two thoughts can differ. A tool for that (`check_project`) is planned ([chapter 8](#8-checklists)); until it exists, this table is the checklist.

[▲ Back to top](#-table-of-contents)

---

## 8. Checklists

Two lists, for two moments: **when the skeleton of a new library is ready** and **before the library is uploaded**. Every item is a thing that can be answered yes or no. The reasons are in the chapters the items point to.

### The skeleton is ready

- [ ] The name follows the [rules of the name](#the-rules-of-the-name): `NAME` in lowercase letters, digits and single hyphens, `IMPORT` is not a Python keyword.
- [ ] The items of the [repository table](#1-the-repository-at-a-glance) exist (`docs/` too: the generator makes the folder, and git keeps it from the first helper README on, [4.10](#410-docs)), and nothing else lies in the root (the tools are in `__DOC__/_tools/`, [chapter 6](#6-outside-the-repository)).
- [ ] `.gitignore`, `.gitattributes` and `tests.yml` are **identical to their templates** (kind *copy*).
- [ ] No token `@@…@@` is left anywhere; the year in `LICENSE` is set.
- [ ] `src/simplibs/` has **no** `__init__.py`; `py.typed` is **empty** and lies next to the library's `__init__.py` ([4.8](#48-srcsimplibsimport)).
- [ ] `dependencies` in `pyproject.toml` is filled in (or is `[]`), so that `pip install -e ".[dev]"` can run.
- [ ] `pytest` passes the first test, `test_public_api.py` ([4.9](#49-tests)).

### Ready for upload

- [ ] **Nothing is left to do:** a search of the whole repository for `TODO(simplibs)` finds nothing (in PyCharm *Find in Files*, `Ctrl+Shift+F`; in a terminal `grep -rn "TODO(simplibs)" .`), and the headers of the templates are deleted ([chapter 3](#3-five-kinds-of-file)).
- [ ] The README has **no comment** (`<!--`) and **no `<PLACEHOLDER>`** left ([4.7](#47-readmemd)); the CHANGELOG has no comment left.
- [ ] **Every row of the table in [chapter 7](#7-the-same-fact-in-several-places) agrees:** the Python versions, the name, the version, the dependencies, the error names, the licence, the public names, the helper READMEs, the typing marker, the tests badge.
- [ ] `CHANGELOG.md` has the section of the version with **a real date**; a first release also has the five fixed sections ([4.6](#46-changelogmd)).
- [ ] The tests pass on the author's machine with the floor met (`python -m pytest --cov --cov-report=term-missing`), and the CI is green in **all** its jobs ([4.4](#44-testsyml-and-the-tests-badge)).
- [ ] `dist/`, `build/` and `*.egg-info/` were deleted **before** the build, and the wheel contains `py.typed` (`python -m build`, then `python -m zipfile -l dist/*.whl`).
- [ ] The repository holds only the ten items; the working files are in `__DOC__/`, or in the root under names that `.gitignore` leaves out ([chapter 6](#6-outside-the-repository)).
- [ ] No secret (token, recovery code, password) lies anywhere in the folder.

The steps of the upload itself are in the [release guide](README_GUIDE_RELEASE.md).

### What will check it

| Check | What it verifies | State |
|---|---|---|
| the skeleton against `MANIFEST.toml` | the files exist, the copies are identical, no token is left | ✅ `check` |
| the search for `TODO(simplibs)` | that nothing is unfinished | ✅ `check` |
| `check_project` 🟡 | the rows of the table in [chapter 7](#7-the-same-fact-in-several-places): `pyproject.toml` × README × CHANGELOG × code | ✅ the version, the Python versions, the year of `LICENSE` and the dependencies in *Installation*; the rest by going through the table row by row |
| the project file and the legend | the package is typed in all three places or in none, the coverage measures this package with a floor of 100 %, the keyword, `## Legend` | ✅ `check` |
| the README search | no `<!--` and no `<PLACEHOLDER>` is left | ✅ `check` |
| the links and anchors of the guides and the READMEs | every relative link leads to a file and, with `#`, to a heading | ✅ `check` (`link-broken`) |

The command `check` of `simplibs-guide` runs the rows marked ✅ ([the reference](../src/logic/README_GUIDE_CHECK_LIBRARY.md)) and also checks that `src/simplibs/` has no `__init__.py`; the rest of `check_project` comes later. Tools marked 🟡 are planned; they are written after this guide, so that they check what the guide says and not the other way round.

**A deviation you meant** is written in `pyproject.toml`, with a reason, so that `check` does not report it again:

```toml
[[tool.simplibs-guide.check.ignore]]
path = "docs/**"
reason = "the guides write the tokens and the TODO marker on purpose, to describe them"
```

* `path` is a pattern relative to the library folder, written with `/` (`*` for a part of a name, `**` for any folders). `reason` is required.
* `checks` is optional: the names of the checks that leave those files out (`token-left`, `todo-left`, `comment-left`, `placeholder-left`, `link-broken`, and `typing-differs`, `coverage-differs`, `keyword-missing`, `legend-missing`, `dependency-differs`). Without it a rule means the four searches for something left, and the links of its files are still checked.
* A missing file and a changed copy are always reported; so are the versions and the year of `LICENSE`.
* A rule that matches no file is a finding (`ignore-unused`), so that a rule does not outlive its files.

[The reference](../src/logic/README_GUIDE_CHECK_LIBRARY.md#the-rules-of-the-author) has the details.

[▲ Back to top](#-table-of-contents)

---

## 9. Open questions

Seen, **not yet decided**:

* **The tools beyond the first ones.** The commands `new` (the generator) and `check`, the unpacking script and the packing script are decided. Still open: a command that renews the tools of an older library, and the rest of `check_project`. A way to mark a deviation you meant is built ([chapter 8](#what-will-check-it)).
* **The public names** (the row marked 🟡 in [chapter 7](#7-the-same-fact-in-several-places)). Whether the README and the helper READMEs must list exactly what `__all__` holds is not written as a rule anywhere.
* **Checking the README.** A finished README has no `TODO(simplibs)`, because its placeholders are `<…>`; how a tool recognizes an unfinished one ([4.7](#47-readmemd)) is open.
* **The upload.** The steps of the release, the choice between the manual `twine` upload and an upload from GitHub Actions without a token (*Trusted Publishing*), and the optional step `twine check dist/*`, which the author knowingly skips, are in the release guide.
* **`Development Status`.** The template jumps from `3 - Alpha` to `5 - Production/Stable` at 1.0.0 and leaves `4 - Beta` out ([4.5](#45-pyprojecttoml)); whether that is the rule for every library is not confirmed.
* **A `__version__` in the root.** The version lives in `pyproject.toml` only, and the template of the root holds no `__version__`; whether a library should offer it is not covered.
* **Libraries to bring in line,** seen when this guide was written: `text` has no classifier `Typing :: Typed`; the classifiers of `cli`, `extractor` and `text` stop at Python 3.13 while the matrix of the template has 3.14; their `pyproject.toml` has no `fail_under`; the `.gitignore` and `LICENSE` of the older libraries have CRLF endings and there is no `.gitattributes`; the `CHANGELOG` of `file` has the older sections and wrapped lines, that of `cli` has a template comment left in it, and that of `logger` has one line twice and an empty bullet. Each is corrected when its library is next touched.

[▲ Back to top](#-table-of-contents)

---
