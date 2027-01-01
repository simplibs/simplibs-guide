# 🧪 Guide: Workflow, how files are handed over and changed

Status: 🟡 **in use**. It is among the collaboration guides because it applies to every file the assistant hands over, not to tests alone. Written from the way the `logger` tests were delivered and from the batches of this guide.
The agreement around the mechanics (the start of a thread, one thing at a time, the hand-over) is in [README_GUIDE_COLLABORATION](README_GUIDE_COLLABORATION.md).

The tests (and the code) of a library are produced **in batches that one script turns into files**, and changed **by small scripts that replace
only what must change**. This guide describes both, the order of a build, and what a reply contains. It applies to tests and to code alike.

---

## 🧭 Table of Contents

* [Why this way](#why-this-way)
* [The batch: many files in one text](#the-batch-many-files-in-one-text)
* [A folder as one text](#a-folder-as-one-text)
* [The change: an apply script](#the-change-an-apply-script)
* [Correcting an existing library: audit, package, apply](#correcting-an-existing-library-audit-package-apply)
* [The order of a build](#the-order-of-a-build)
* [What a reply contains](#what-a-reply-contains)
* [The loop with a run on the author's machine](#the-loop-with-a-run-on-the-authors-machine)
* [When a test fails](#when-a-test-fails)
* [What can and cannot be verified in the sandbox](#what-can-and-cannot-be-verified-in-the-sandbox)
* [Starting a library: the hand-over](#starting-a-library-the-hand-over)
* [Open questions](#open-questions)

[⬅️ Back to the guide](../README_GUIDE.md)

---

## Why this way

* **One text, many files.** The AI writes one file in which a marker line splits the files; one click creates the whole structure. No copying, no files lost on the way.
* **A change does not rewrite a file, as a rule** (a deliberate exception is named below). A rewritten file hides what changed and can silently undo an earlier decision. A patch names the exact old text and the new
  text, and **fails loudly** if the old text is not there exactly once (a text that is already changed is reported and skipped).
* **Both are checkable.** The batch is a text the author can read before running; the patch is a list of replacements the author can read.

[▲ Back to top](#-table-of-contents)

---

## The batch: many files in one text

A batch is a text file. Every file in it starts with a **marker line**: the characters `#`, a space, `>>>`, a space and then the relative path
(for example `# >>> tests/prompts/test_prompt_int.py`, written at the very start of its line), and its content follows up to the next marker or the end of the text.

| Rule | Why |
|---|---|
| The path is **relative** and has no `..` | the script refuses anything that could write outside the project |
| A marker at the start of a line is **always a marker** | a file's content must never contain a line that starts like one, because the script would split the file at it; a document that must show a marker writes it inside a sentence |
| Blank lines around the content are stripped, the file ends with **one** newline, written as UTF-8 with LF | the same bytes on every system |
| **A path appears once per batch** | two files with one path would silently overwrite each other |
| A later batch may contain a path of an earlier one **only on purpose** | it replaces that file; the reply says so |
| **A batch has a number** and is handed over under its own name: `markdown_batch_01.txt`, `markdown_batch_02.txt`, … | one name for every batch makes each overwrite the last, and the earlier ones are lost (this has happened) |

The script is [`create_files.py.tmpl`](../../src/simplibs/guide/templates/scripts/create_files.py.tmpl): the author's script plus a few safeguards. It lies in `__DOC__/_tools/` as `_create_files.py` and takes the batch file **on the command line**; `BATCH_FILE` at its top, `_create_files_batch.txt` **next to the script**, is only the default, and a batch with no marker line stops it with `No marker lines found: paste a batch into the file <path>.` The command `simplibs-guide create-files <batch>` has no default: the batch is always named, and a relative name is taken from where the command is run ([the batch guide](../src/logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md)),
**checks every path first and writes only then**, and prints `Created` or `Overwritten` for each file, so an overwrite is visible. `--dry-run` lists what would be created or overwritten and writes nothing. An empty content makes an empty file (for `py.typed`), and any other content ends with one newline.

A batch can carry **non-file things too**: an apply script is a file in the batch (`apply_tests_4.py`) and the author runs it after creating the files.
The names of batches and scripts are agreed in [the agreement](README_GUIDE_COLLABORATION.md#names-that-do-not-repeat).

[▲ Back to top](#-table-of-contents)

---

## A folder as one text

The batch also goes **the other way**: a folder can be packed into one batch, in the same marker format, so that it travels as one text.

| You want to … | Use | What you get |
|---|---|---|
| hand a folder over as files | a zip: `simplibs-guide zip` (or `_create_code_zip.py`) | the files, without what git leaves out |
| hand a folder over as one text that `create-files` makes into files again | `simplibs-guide create-batch` (or `_create_batch.py`) | `<folder name>_batch.txt` |
| let the assistant **read** the code and nothing else | `simplibs-guide create-bare-batch` (or `_create_bare_batch.py`) | `<folder name>_bare_batch.txt`: only the `.py` files, without comment lines, docstrings and design notes |

* **A bare batch is for reading only.** It is lossy on purpose, so it is not meant to be unpacked into files; use `create-batch` for that ([the note on the bare batch](../src/logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#a-note-on-the-bare-batch)).
* **What is packed is what a zip would pack:** the same lists leave out what git leaves out. A file that is not UTF-8 text, or has a line that starts with `# >>> `, is left out and **named with its reason** ([the note on what is left out](../src/logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#a-note-on-what-is-left-out-and-that-it-is-said)).
* **A batch of a folder holds the whole code, so it is never committed:** `.gitignore` leaves out `/*_batch.txt` in the root, and the output goes to the **current folder**, not into the folder that is packed (`-o` says another place).
* **`--dry-run` lists and writes nothing**, and `--max-depth N` limits how deep the files lie (`0`: the files of the folder itself).

These three go, like a zip, **from the author to the assistant**. What the assistant sends back is in the form the author chooses: a batch of new files, an apply script ([what a reply contains](#what-a-reply-contains)), a zip of the changed files, or a complete zip ([correcting an existing library](#correcting-an-existing-library-audit-package-apply)). Every form comes with the list of all changes in the reply.

*Why:* a zip keeps the files as they are, a batch makes a folder one text, and a bare batch leaves the assistant a good deal less to read when only the signatures and the logic matter.

[▲ Back to top](#-table-of-contents)

---

## The change: an apply script

When a file changes in a few places, the reply is usually **an apply script**, not a new file; a file that changes in most of its lines is the exception, below. Template: [`apply.py.tmpl`](../structure/templates/scripts/apply.py.tmpl).
It is named `apply_<topic>_<N>.py`.

```python
EDITS = {
    "tests/prompts/test_prompt_int.py": [
        ("old text, exactly as it is now", "new text"),
    ],
}
```

* **Each old text occurs exactly once** in its file; zero or two or more is an error and nothing is changed.
* **A text that is already changed is skipped, not an error:** the old text is gone and the new one is there, so the script reports it as already applied and running it twice is safe.
  A text that is neither the old nor the new one is still an error. (A deletion cannot be recognised as done, because there is no new text to find.)
* **All files are checked before any is written**, so a failing script leaves everything as it was, and `--dry-run` prints what would happen and writes nothing.
* **Line endings are kept** (LF or CRLF): only the replaced text changes.
* **One place, one edit.** Several new lines under one anchor are written as **one** edit. Two edits that start from the same old text would apply again on a second run and double the lines; the template refuses such a pair before anything is written.
* **A whole new file** is not a patch; it goes in a batch (the second template below is the exception).
* **To replace a whole section** of a Markdown file, `SECTIONS` uses the heading and the next `---` line as its limits.
* **Scripts are numbered** (`apply_tests_4.py`) and run in order; the reply says in which order.

*When not:* a file that changes in most of its lines is clearer as a whole file in a batch, **on purpose**: the reply says that it replaces the file.

### When files also move or go

A change that moves folders, deletes files and creates a few new ones as well as editing is done in **one step** with the second template, [`apply_with_moves.py.tmpl`](../structure/templates/scripts/apply_with_moves.py.tmpl). It holds the same
`EDITS` and `SECTIONS`, and the blocks `RENAMES`, `NEW_FILES`, `DELETES` and `CLEAN_DIRS`. The same rules hold: everything is checked first and nothing is written when anything does not fit, and the second run writes nothing. The order is
moves, new files, deletes, edits, empty folders (with their `__pycache__`). An edit of a moved file is written under the **new** path and read from the old one. The script also refuses a new file that is the target of a move, and an edited file that is also deleted.
It is a recommendation for the day it saves the author three separate steps; the default stays: new code in a batch, small edits in a script. New files made by the script have `\n` line endings; `_fix_line_endings.py` of the release guide makes them match the project.

### Before the script is handed over

When the assistant has the library (a zip), it is tried on a clean copy before it goes out: `--dry-run` (every edit found exactly once); the real run; a **second run that writes nothing** (everything is "already applied");
`python -m compileall`; a check that every relative import points at a file that exists; and, where it is possible, a short run of the changed behaviour, best as a **comparison of the old and the new state**. The last step found in practice what reading did not (a race on the first creation, a keyword used as a name). When the assistant has no library, the reply says that the script was not tried.

[▲ Back to top](#-table-of-contents)

---

## Correcting an existing library: audit, package, apply

A library that exists is not rebuilt, it is **corrected**, in three steps that are kept apart:

1. **Audit.** The assistant reads the code, the documents and the output of `simplibs-guide check` against the guide and lists what differs, each finding with its place and the rule it breaks. It changes nothing.
2. **Package.** The findings are grouped into **batches** by topic, and every batch is [agreed before it is made](README_GUIDE_COLLABORATION.md#a-batch-is-agreed-before-it-is-made): what it will contain, and whether anything is still needed from the author. A batch is **one apply script** for edits of existing files (all documentation), or a **batch of files** for files that are new or rewritten heavily. When the corrections are many or spread over the library, the result can instead be **one corrected zip** (see below).
3. **Apply.** The author runs one batch at a time (`--dry-run` first) and says that it went through; then comes the next one. Every reply lists **every change**, so the author keeps the overview. With a corrected zip the author reads the diff first and then takes the files over.

*Why three steps:* an audit that corrects while it reads leaves the author with changes that nobody agreed, and a correction made before the whole list is known may have to be made again.

*A mark added to a library that already has tests:* tests that compare the field `exception` of a card exactly
(`exception=ValueError`) then fail and are changed to `exception=(Simplibs<Name>Error, ValueError)`. This is expected
and is not a fault of the change.

*Why one batch at a time:* the next batch is written against the state the author really has. An apply script checks that every old text occurs exactly once, so a script written for a state that no longer exists stops and writes nothing.

*The zip.* When many files of an existing library change, the assistant can return the library as a zip, so nothing has to be copied file by file: a zip of **only the changed files**, or a **complete zip** of the folder, as the author prefers. The zip does not come alone: the reply lists **every change** (the file, what changed, why). A diff against the original (for example `changes.diff`, as a separate file and not inside the zip, so that it cannot end up in the library) is a possible addition when the author wants to read the changes in that form, not a condition. *Why:* a bundle on its own hides what changed, so the list in the reply is what makes it safe; the author should always be able to see what moved. *When not:* the author can ask for any other form at any time, or turn the zip down; a new library stays a batch.

The audit of a library with the whole guide is the case in which [the whole guide is handed over](README_GUIDE_COLLABORATION.md#threads-of-a-new-library): `guide-set-all.zip` holds it.

[▲ Back to top](#-table-of-contents)

---

## The order of a build

A library's tests are written from the inside out, **in the order of its layers** (`LAYERS` in `test_architecture.py`), so that each batch only uses what an earlier batch already tested:

| Batch | Contents | Why here |
|---|---|---|
| 1 | `conftest.py` (the blocks the library needs), then the layers that depend on nothing: constants, annotations, patterns | nothing depends on anything else |
| 2… | **one layer after another, in the order of `LAYERS`**; inside a layer from the deepest folders up: the raisers and validations first (in `_validations/`, beside their logic or their helper), then the helpers by kind, then the main logic, class by class, function by function; rules and actions with their tools | a layer uses only layers that are already tested, and every test that checks a refusal refers to a pinned card |
| next | the optional summary tests of the definition folders, in `tests/integration/` | they combine the pieces |
| last | `test_public_api.py`, `test_architecture.py` | they check the whole, so they come last |

A library whose folders are not layers is written in this order: constants, raisers, helpers, the logic, the definition folders, the two last tests.

A small library is one batch, a large one is several; **the order inside a batch follows the table**. Where code and tests are written together, the code batch of a layer comes first.

[▲ Back to top](#-table-of-contents)

---

## What a reply contains

1. **The batch** (and apply scripts, if any) as files.
2. **A list of what it creates**: the count of files and of tests, grouped by folder.
3. **Observations**: behavior the code has that is surprising or undocumented, and that a test now pins down — each marked **pinned** (a test fixes it) or **not pinned** (only noted). These are the most valuable part of a reply; the author decides for each whether
   the code or the test is wrong.
4. **Deviations from the guide**, each with its reason (a kind of code the guide has no recipe for, a tool not used because it does not fit).
5. **What was not verified** and why ([below](#what-can-and-cannot-be-verified-in-the-sandbox)).
6. **The command to run** and what to send back.

[▲ Back to top](#-table-of-contents)

---

## The loop with a run on the author's machine

```
the AI writes a batch ──► the author creates the files and runs the tests
        ▲                                   │
        │                                   ▼
an apply script with the fixes  ◄── summary line + coverage table + failures
```

* The run on the author's machine is the **verification**; a reply is never "done" before it.
* **What the author sends back:** the summary line, the coverage table (the `Missing` column), and the **full text** of every failure.
* **The answer is an apply script**, not a rewritten batch. Coverage gaps get new tests in a new batch; failures get fixes in an apply script.
* **A gap is first asked: is the branch reachable?** A branch that no input can reach is dead code — removed from the code, or marked with its reason
  ([C7](../tests/README_GUIDE_TESTS.md#the-conventions)) — and not a missing test.

[▲ Back to top](#-table-of-contents)

---

## When a test fails

A failure has three possible causes, and the decision is the author's:

| The test says | The code says | Decision |
|---|---|---|
| a documented behavior | something else | the **code** is wrong; fix the code, keep the test |
| a guess about behavior | a reasonable behavior | the **test** is wrong; fix the test, and note the behavior as an observation |
| a behavior the docs do not mention | a surprising behavior | **ask**; if it is intended, document it and pin it (principle 6), if not, it is a bug |

A test is **never** weakened just to pass. A failure that exposes a surprise is the test doing its job.

[▲ Back to top](#-table-of-contents)

---

## What can and cannot be verified in the sandbox

The AI's workspace usually has no network, no `pytest` and none of the `simplibs-*` packages. So:

| Can be checked there | Cannot |
|---|---|
| every `.py` file compiles (`python -m py_compile`) | that the tests pass |
| the batch's markers, paths and duplicates | the coverage |
| apply scripts match the texts they target (a dry run) | behavior on the three systems |
| links and anchors in the guide's Markdown | any test that imports the library |

**A partial check is still possible** when the code under test is pure logic: the dependencies can be replaced by small shims and `pytest` by a stub, and the line coverage of that run can be measured with the standard library `trace`. It is a rehearsal, not a proof: the reply says what was measured (for example "line coverage of `logic/`, with shims") and that branch coverage, the real tools and the real libraries were not.

A rehearsal finds the mistakes of the **test** before the author's run: a wrong expected value, a typo, an import that does not exist.

* **A mutation, in the same place.** Break a copy of the code in two or three places (a constant, a branch, the order of two arguments) and run again; a rehearsal in which nothing fails proves nothing.
* **`python -B`**, or `__pycache__` deleted, after every edit of the code in the sandbox: a bytecode file written in the same second can hide the change. **The opposite holds too:** with `-B` a test that imports a script into a temporary folder passes in the sandbox and fails on the author's machine on the `__pycache__` it leaves, so run once also **without** `-B`.
* **The shims are written from the READMEs**, so a failure may be the shim's and not the library's; the reply says which.
* **A scan of the code proves nothing about a run.** A tool that only reads the files (a scanner of the calls, of the imports) shows what is written, not what works; only a run proves a call.
* **What it never shows:** the real tools, the real messages, branch coverage, the other systems. It is never reported as "the tests pass".

The reply says plainly which of these were done. **The author's run is what proves the tests.**

[▲ Back to top](#-table-of-contents)

---

## Starting a library: the hand-over

For a new library the author hands over, in one thread, only these:

1. **The set of the guide for the thread:** `guide-set-code.zip`, `guide-set-tests.zip` or `guide-set-docs.zip` from [`docs/zips/`](../zips/README_ZIPS.md), each with only the part of the guide that the thread needs (for an audit, or any work that reads everything, `guide-set-all.zip`, which holds all of it).
2. **The filled-in brief of the thread** ([`CODE_BRIEF`](../code/templates/CODE_BRIEF.md.tmpl), [`TESTS_BRIEF`](../tests/templates/TESTS_BRIEF.md.tmpl) or [`DOCS_BRIEF`](../readme/templates/DOCS_BRIEF.md.tmpl)).
3. **The library's code** (`src/`) and its README.
4. **The README of any testing tool** the library's types are tested with, if it is not in the guide's catalog.

Reading many large files uses up the work budget of a thread, so **one library per thread**, and the guide is uploaded fresh every time: a new thread remembers nothing.

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **A batch for code** (not tests) has the same mechanism, but its order of build and its checks belong to the code guide, not to this one.
* **The batch's marker** is a convention of the script; a content that must contain a marker-looking line has no escape yet.

[▲ Back to top](#-table-of-contents)
