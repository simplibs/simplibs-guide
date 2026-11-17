# 📚 Guide: simplibs-guide, how a library of `simplibs` is made

Status: 🟡 **in use**. The entrance to the guides; the details are in the guides themselves. The status at the top of a guide is ✅ settled or 🟡 in use (tested on new libraries, small additions expected).

`simplibs-guide` is the library of level **00**: the texts of the guides, the templates and (later) the tools for making the libraries of `simplibs`. It holds no library code that other libraries import.
Everything in it is a way that has worked, **not a law**: where a guide says *usually*, it means it, and where it names an exception (*when not*), the exception is as much a part of the advice as the rule.

---

## 🧭 Table of Contents

* [The guides](#the-guides)
* [The levels of the libraries](#the-levels-of-the-libraries)
* [A library in three threads](#a-library-in-three-threads)
* [How the folder is laid out](#how-the-folder-is-laid-out)
* [Where to start](#where-to-start)
* [Open questions](#open-questions)

---

## The guides

| Guide | What it answers | Where |
|---|---|---|
| **Code** | how the code of a library is written: files, imports, functions, classes, errors, notes | [`code/README_GUIDE_CODE.md`](code/README_GUIDE_CODE.md) and its three sections |
| **Tests** | what the tests of a library hold and when they are done | [`tests/README_GUIDE_TESTS.md`](tests/README_GUIDE_TESTS.md), [the test of an exception function](tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md) |
| **README** | how the main README and the helper READMEs are written | [`readme/README_GUIDE_MAIN_README.md`](readme/README_GUIDE_MAIN_README.md), [`readme/README_GUIDE_HELPER_READMES.md`](readme/README_GUIDE_HELPER_READMES.md) |
| **Structure** | which files a library has, how they are named and filled in | [`structure/README_GUIDE_STRUCTURE.md`](structure/README_GUIDE_STRUCTURE.md) |
| **Release** | how a library gets to GitHub and PyPI | [`structure/README_GUIDE_RELEASE.md`](structure/README_GUIDE_RELEASE.md) |
| **Workflow and collaboration** | how files are handed over and changed, how the author and an AI assistant work together | [`collaboration/README_GUIDE_WORKFLOW.md`](collaboration/README_GUIDE_WORKFLOW.md), [`collaboration/README_GUIDE_COLLABORATION.md`](collaboration/README_GUIDE_COLLABORATION.md) |

[▲ Back to top](#-table-of-contents)

---

## The levels of the libraries

| Level | Role |
|---|---|
| **00** | the ground: the guides, the templates and the tools; no library code that others import (this library) |
| **01** | foundations: general bricks everybody uses, kept small on purpose |
| **02** | extensions of level 01 for one purpose |
| **03+** | specialised libraries on top of levels 01 and 02 |

The levels say what a library builds on; they are a help for the map, not a rule ([2.1 of the code guide](code/README_GUIDE_CODE.md#21-levels)).

[▲ Back to top](#-table-of-contents)

---

## A library in three threads

A new library is made in **three threads, one after another**. A thread that holds code, tests and documentation at once cannot finish any of them cleanly, and a long thread gets dearer with every message ([the agreement](collaboration/README_GUIDE_COLLABORATION.md#threads-of-a-new-library)).

| Thread | The work | Attach from the guide | Brief | The thread ends with |
|---|---|---|---|---|
| **1. Code** | the content of `src/simplibs/<IMPORT>/` | the code guide with its three sections and templates; [chapter 2 of the structure guide](structure/README_GUIDE_STRUCTURE.md#2-names-one-name-three-shapes) (the names); the workflow and collaboration guides | [`CODE_BRIEF`](code/templates/CODE_BRIEF.md.tmpl) | the code with its `_DESIGN_NOTES`, handed over |
| **2. Tests** | the content of `tests/` | the tests guides with their templates; the workflow and collaboration guides; the `src/` of this library | [`TESTS_BRIEF`](tests/templates/TESTS_BRIEF.md.tmpl) | a run with the coverage floor reached |
| **3. Documentation and upload** | the README, `docs/`, the project files (`pyproject.toml`, `LICENSE`, `.gitignore`, `.gitattributes`, `tests.yml`), the CHANGELOG, a check of all the files, and the upload | the README guides with their templates; the structure guide, with the templates and `MANIFEST.toml` of `src/simplibs/guide/templates/`; the release guide; the workflow and collaboration guides | [`DOCS_BRIEF`](readme/templates/DOCS_BRIEF.md.tmpl) | the library on PyPI |

**Reviewing an older library** is the case where the whole guide is handed over.

Every thread opens with a [first message](collaboration/templates/FIRST_MESSAGE.md.tmpl) and ends with a [hand-over](collaboration/templates/HANDOVER.md.tmpl) for the next one.
Attach the guide **fresh** in every thread, not an older copy, and attach only what the thread needs: a large file is read at the cost of the thread.

*When not:* a very small library can go through in fewer threads, if the author keeps the pieces apart.

[▲ Back to top](#-table-of-contents)

---

## How the folder is laid out

```
docs/
├── README_GUIDE.md                 this file
├── code/                           the code guide: sections/, templates/
├── tests/                          the tests guides: sections/, templates/
├── readme/                         the README guides: templates/, examples/
├── structure/                      the structure and release guides, templates/scripts/ (the apply script)
└── collaboration/                  workflow and collaboration, templates/
```

Each area keeps the same three kinds of folder: `sections/` (parts of a long guide), `templates/` (files to copy and fill in) and `examples/` (real files as they look). `src/simplibs/guide/templates/MANIFEST.toml` says which template becomes which file of a new library (the templates that the commands read live there, in the wheel; the templates that only the guide reads stay in `templates/` of their area).

[▲ Back to top](#-table-of-contents)

---

## Where to start

* **A person who reads the guides:** the structure guide (chapter 1, the repository at a glance), then the code guide (chapter 1, the ideas), then the area that is needed.
* **An AI assistant that works on a library:** the first message and the brief of the thread, then the guide parts of the table above.
* **Someone who wants only the shape of a README:** the main README guide and one of the examples in `readme/examples/`.

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **The tools** (`check_docs.py` for the links and anchors, a generator of a new library from `MANIFEST.toml`) are planned in `src/simplibs/guide/`; none exists yet. The checks of the READMEs that go beyond the links (counts, examples, the *Under the hood* blocks) are described in [the helper guide](readme/README_GUIDE_HELPER_READMES.md#order-of-writing-and-the-checks) and are planned as checks of `simplibs-guide`. The templates of the skeleton and `MANIFEST.toml`, which the generator reads, already live in `src/simplibs/guide/templates/`.
* **The numbers** that some guides still quote (how many libraries, how many files) are a snapshot of the libraries at one moment, not a rule.

[▲ Back to top](#-table-of-contents)
