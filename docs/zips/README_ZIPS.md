# 📦 The Sets of the Guide

The guides of `simplibs-guide` are many, and a thread needs only some of them. This folder holds four ready zips: one for each thread of a library (code, tests, documentation) and one with the whole guide. You download one file, hand it to an AI assistant, and the assistant has what the thread needs and nothing else.

[▲ Back to the entrance of the guides](../README_GUIDE.md)

---

## 🧭 Table of Contents

* [The sets](#the-sets)
* [How to use a set](#how-to-use-a-set)
* [What is inside](#what-is-inside)
* [Is a set up to date?](#is-a-set-up-to-date)
* [How the sets are made](#how-the-sets-are-made)
* [Why the zips are in the repository](#why-the-zips-are-in-the-repository)

---

## The sets

| Thread | Zip | The work | Starts with |
|---|---|---|---|
| **Code** | [`guide-set-code.zip`](guide-set-code.zip) | the code of a library, `src/simplibs/<IMPORT>/` | the code guide |
| **Tests** | [`guide-set-tests.zip`](guide-set-tests.zip) | the tests of a library, `tests/` | the tests guides |
| **Documentation and upload** | [`guide-set-docs.zip`](guide-set-docs.zip) | the README, `docs/`, the project files, the CHANGELOG and the upload | the README guides and the release guide |
| **All** | [`guide-set-all.zip`](guide-set-all.zip) | everything that reads the whole guide: an existing library brought in line with it (the audit and the corrections), or a question across the chapters; it also holds the templates and the documentation of the tool, but not the code of `src/` | the workflow guide (the chapter on correcting an existing library) and the structure guide |

A library is made in three threads, one after another ([the threads](../README_GUIDE.md#a-library-in-three-threads)). The first three sets are the table of that section made into files; the fourth holds the whole guide, for any work that reads everything.

[▲ Back to top](#-table-of-contents)

---

## How to use a set

1. Download the zip of the thread you are about to start.
2. Open the thread, say that you work on the micro-library system `simplibs`, attach the zip together with the code of your library (or a description of it), and ask the assistant to read `START_HERE.md` first, because it holds what the work needs. For example:

   > We are working on the micro-library system `simplibs`. In this thread we write the tests of a library. The attached zip is the guide for this work: please read `START_HERE.md` in it first, and then the guides it names. The code of the library is attached too.

3. When the thread ends, start the next one with its own set. It is better not to hand over all three together: each set holds only the part of the guide that its thread uses, and the assistant reads only what it is given, at the cost of the thread. Work that needs all of the guide (a review, an audit, a question across the chapters) takes `guide-set-all.zip`, which holds it.

The fuller first message and the hand-over between threads are in [`collaboration/templates/`](../collaboration/templates/).

[▲ Back to top](#-table-of-contents)

---

## What is inside

Every set holds the **common part**:

* `README.md`, the main README of the library (an overview of what `simplibs-guide` is and does),
* `docs/README_GUIDE.md` and `docs/README_GUIDE_INDEX.md`, the entrance of the guides and the index of their rules,
* `docs/collaboration/` (how the author and the assistant work together, and the workflow of hand-overs),
* `docs/structure/` (the structure guide, the release guide and the template of the apply script),

and, at its root, a file `START_HERE.md` that the script writes: what the set is for, which files to read and in what order, what is inside, and which files are **not** inside.

And each set holds the part of **its thread**:

| Set | Its own part |
|---|---|
| **code** | `docs/code/` (the code guide, its sections and templates), and the template `__init__.py.tmpl` |
| **tests** | `docs/tests/` (the tests guides, their sections and templates), and the templates `test_architecture.py.tmpl`, `test_public_api.py.tmpl`, `tests.yml.tmpl` and `pyproject.toml.tmpl` |
| **docs** | `docs/readme/` (the README guides, their templates and examples), and the whole of `src/simplibs/guide/templates/files/` with `MANIFEST.toml` |
| **all** | `docs/code/`, `docs/tests/` and `docs/readme/` with all their sections and templates, the whole of `src/simplibs/guide/templates/`, the documentation of the tool (`docs/src/`) and this README |

What is **not** in the sets is the code of `simplibs-guide` itself and its tests, and the three thread sets also leave out its `docs/src/`: the sets are the manual for making another library, not the library of the manual.

The guides link to one another across the areas (a code guide to the tests guide, for example), so a few links in a set lead to a file that the set does not hold. `START_HERE.md` lists them, so the assistant knows to ask for such a file instead of guessing what it says.

The text files are packed with LF line endings, so a set is the same on every machine.

[▲ Back to top](#-table-of-contents)

---

## Is a set up to date?

The first lines of `START_HERE.md` in every set say the **version** of `simplibs-guide` that the set was made from and a **contents id**: twelve characters that change with every change of any file of the set, even before a version changes. A set with an older version, or an id that the author does not recognize, is older than the guide.

The author does not have to compare by eye: `python docs/zips/_create_guide_sets.py --check` compares the zips with the folders and ends with `1` when one is missing or stale.

The names of the zips do not carry the version on purpose: a name that never changes keeps the links to it working, and an old zip cannot stay behind.

[▲ Back to top](#-table-of-contents)

---

## How the sets are made

The script `_create_guide_sets.py` lies in this folder, next to the zips, and has the whole recipe at its top: the table `COMMON` (what every set holds) and the table `SETS` (what each set holds, and which files `START_HERE.md` tells to read). That is the one place to change.

```text
python docs/zips/_create_guide_sets.py             make the zips; a zip that is already right is left alone
python docs/zips/_create_guide_sets.py --dry-run   list what would be packed, write nothing
python docs/zips/_create_guide_sets.py --check     compare the zips with the folders, write nothing
```

* It uses only the standard library (Python 3.11 or newer) and finds the root of the library from its own place, so it is not made to be moved; when it lies elsewhere, it says where it expects itself.
* A path of the tables that does not exist stops it before anything is written, so a renamed guide cannot leave a set silently without it.
* Caches (`__pycache__`), the folders `_old` and the files of the system (`.DS_Store`, `Thumbs.db`) are never packed.
* The same files give the same zip, byte for byte: the entries are sorted, and their time, rights and compression are fixed. Git stores a zip again only when something in it really changed.

**When to make the sets again:** after any change of a guide or a template that a set holds, and always before a release; then the zips are committed with the change. The checklist of the release has the step.

[▲ Back to top](#-table-of-contents)

---

## Why the zips are in the repository

They are a part of the library: a person who writes code for a library of `simplibs` does not have to work with `simplibs-guide` at all; the zips are the guide, ready to hand over.

* The `.gitignore` of the root leaves out every `*.zip`. This folder has a `.gitignore` of its own with the line `!*.zip`, so the zips are committed and the `.gitignore` of the root stays the same as its template.
* `simplibs-guide zip` leaves out every zip, in every folder, so the sets do not travel inside the zip of the library.
* `docs/` is not part of the wheel, so the sets do not go to PyPI.

[▲ Back to top](#-table-of-contents)
