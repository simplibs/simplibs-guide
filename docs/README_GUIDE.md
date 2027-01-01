# 📚 Guide: simplibs-guide, how a library of `simplibs` is made

Status: 🟡 **in use**. The entrance to the guides; the details are in the guides themselves. The status at the top of a guide is ✅ **settled** (tried in practice on the libraries) or 🟡 **in use** (used, additions expected). The guide has been tried mostly by bringing existing libraries in line; a new library made with it from nothing, through code, tests and documentation, is still to be tried.

`simplibs-guide` is the library of level **00**: the texts of the guides, the templates and the tools (the command `simplibs-guide`) for making the libraries of `simplibs`. It holds no library code that other libraries import.
Everything in it is a way that has worked, **not a law**: where a guide says *usually*, it means it, and where it names an exception (*when not*), the exception is as much a part of the advice as the rule. A library that departs from a guide for a reason of its own (a case nobody foresaw, or a reason that has not been written down yet) is the author's call: the check only points the departure out, and the author decides whether to keep it or to bring the code in line. The guide is there to give wings, not to put on shackles. A word such as *must*, *never* or *always* states either a technical fact (something breaks otherwise) or the default that has worked.

The main use of the guide is a **new library**: it is written along the guide from its first `0.x` line, so that the step to `1.0.0` is mostly a check ([from 0.x to 1.0.0](structure/README_GUIDE_RELEASE.md#from-0x-to-100)). Bringing an older library in line is the second use.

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
| **Index** | where to find a rule: one sentence and a link per rule | [`README_GUIDE_INDEX.md`](README_GUIDE_INDEX.md) |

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

A new library is made in **three threads, one after another**. A long thread gets dearer with every message, because everything in it is read again, and a thread that holds code, tests and documentation at once tends to finish none of them cleanly ([the agreement](collaboration/README_GUIDE_COLLABORATION.md#threads-of-a-new-library)). It is a recommendation: the author decides how the work is split.

| Thread | The work | Attach from the guide | Brief | The thread ends with |
|---|---|---|---|---|
| **1. Code** | the content of `src/simplibs/<IMPORT>/` | the code guide with its three sections and templates; [chapter 2 of the structure guide](structure/README_GUIDE_STRUCTURE.md#2-names-one-name-three-shapes) (the names); the workflow and collaboration guides | [`CODE_BRIEF`](code/templates/CODE_BRIEF.md.tmpl) | the code with its `_DESIGN_NOTES`, handed over |
| **2. Tests** | the content of `tests/` | the tests guides with their templates; the workflow and collaboration guides; the `src/` of this library | [`TESTS_BRIEF`](tests/templates/TESTS_BRIEF.md.tmpl) | a run with the coverage floor reached |
| **3. Documentation and upload** | the README, `docs/`, the project files (`pyproject.toml`, `LICENSE`, `.gitignore`, `.gitattributes`, `tests.yml`), the CHANGELOG, a check of all the files, and the upload | the README guides with their templates; the structure guide, with the templates and `MANIFEST.toml` of `src/simplibs/guide/templates/`; the release guide; the workflow and collaboration guides | [`DOCS_BRIEF`](readme/templates/DOCS_BRIEF.md.tmpl) | the library on PyPI |

**Reviewing an older library**, or any work that reads the whole guide, is the case where all of it is handed over: `guide-set-all.zip` holds it ([the sets](zips/README_ZIPS.md)).

Every thread opens with a [first message](collaboration/templates/FIRST_MESSAGE.md.tmpl) and ends with a [hand-over](collaboration/templates/HANDOVER.md.tmpl) for the next one.
Attach the guide **fresh** in every thread, not an older copy, and attach only what the thread needs: a large file is read at the cost of the thread. The sets in [`zips/`](zips/README_ZIPS.md) are made for this: one for each thread, each with only the part of the guide that the thread needs, and one with the whole guide for a review.

*When not:* a very small library can go through in one thread, if the author keeps the pieces apart.

[▲ Back to top](#-table-of-contents)

---

## How the folder is laid out

```
docs/
├── README_GUIDE.md                 this file
├── README_GUIDE_INDEX.md           the index: one sentence and a link per rule
├── code/                           the code guide: sections/, templates/
├── tests/                          the tests guides: sections/, templates/
├── readme/                         the README guides: templates/, examples/
├── structure/                      the structure and release guides, templates/scripts/ (the apply script)
├── collaboration/                  workflow and collaboration, templates/
├── zips/                           the four sets of the guide (zips), their README and the script that makes them
└── src/                            the helper READMEs of the code of this library, a mirror of src/simplibs/guide/
```

Each area keeps the same three kinds of folder: `sections/` (parts of a long guide), `templates/` (files to copy and fill in) and `examples/` (real files as they look). `src/simplibs/guide/templates/MANIFEST.toml` says which template becomes which file of a new library (the templates that the commands read live there, in the wheel; the templates that only the guide reads stay in `templates/` of their area).

`docs/` has two roles in this library. In every other library it holds only the helper READMEs of the code, mirroring `src/simplibs/<IMPORT>/` ([4.10 of the structure guide](structure/README_GUIDE_STRUCTURE.md#410-docs)); here it also holds the guides, so the helper READMEs of the code of `simplibs-guide` lie one level lower, in `docs/src/`, and their link back to the main README has one `../` more. The names `README_GUIDE_<AREA>` (a guide) and `README_GUIDE_<DOMAIN>` (a helper README of this library) have the same shape; the folder tells them apart.

[▲ Back to top](#-table-of-contents)

---

## Where to start

* **A person who reads the guides:** the structure guide (chapter 1, the repository at a glance), then the code guide (chapter 1, the ideas), then the area that is needed.
* **An AI assistant that works on a library:** the first message and the brief of the thread, then the guide parts of the table above.
* **Someone who wants only the shape of a README:** the main README guide and one of the examples in `readme/examples/`.
* **Someone who looks for one rule:** the [index](README_GUIDE_INDEX.md), which has one sentence and a link per rule.

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **The tools.** The command `simplibs-guide` makes a library from `MANIFEST.toml` (`new`), checks it (`check`), packs it (`zip`) and unpacks a batch (`create-files`); see [the commands in the structure guide](structure/README_GUIDE_STRUCTURE.md#the-commands-of-simplibs-guide). The check `link-broken` of `simplibs-guide check` follows the links and anchors of the guides and the READMEs. Planned: the checks of the READMEs that go beyond the links (counts, examples, the *Under the hood* blocks), described in [the helper guide](readme/README_GUIDE_HELPER_READMES.md#order-of-writing-and-the-checks). The templates of the skeleton and `MANIFEST.toml` live in `src/simplibs/guide/templates/`.
* **The numbers** that some guides still quote (how many libraries, how many files) are a snapshot of the libraries at one moment (21 November 2026), not a rule.

[▲ Back to top](#-table-of-contents)
