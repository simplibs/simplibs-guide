# 🧪 Guide: Workflow, how tests and code are handed over and changed

Status: 🟡 **in use**. It is among the collaboration guides because it applies to every file the assistant hands over, not to tests alone. Written from the way the `logger` tests were delivered and from the batches of this guide.
The agreement around the mechanics (the start of a thread, one thing at a time, the hand-over) is in [README_GUIDE_COLLABORATION](README_GUIDE_COLLABORATION.md).

The tests (and the code) of a library are produced **in batches that one script turns into files**, and changed **by small scripts that replace
only what must change**. This guide describes both, the order of a build, and what a reply contains. It applies to tests and to code alike.

---

## 🧭 Table of Contents

* [Why this way](#why-this-way)
* [The batch: many files in one text](#the-batch-many-files-in-one-text)
* [The change: an apply script](#the-change-an-apply-script)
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
| A marker at the start of a line is **always a marker** | a file's content must never contain a line that starts like one; a document that must show a marker writes it inside a sentence |
| Blank lines around the content are stripped, the file ends with **one** newline, written as UTF-8 with LF | the same bytes on every system |
| **A path appears once per batch** | two files with one path would silently overwrite each other |
| A later batch may contain a path of an earlier one **only on purpose** | it replaces that file; the reply says so |
| **A batch has a number** and is handed over under its own name: `markdown_batch_01.txt`, `markdown_batch_02.txt`, … | one name for every batch makes each overwrite the last, and the earlier ones are lost (this has happened) |

The script is [`create_files.py.tmpl`](../../src/simplibs/guide/templates/scripts/create_files.py.tmpl): the author's script plus a few safeguards. It takes the batch file **on the command line** (`BATCH_FILE` at its top is only the default),
**checks every path first and writes only then**, and prints `Created` or `Overwritten` for each file, so an overwrite is visible. `--dry-run` lists what would be created or overwritten and writes nothing. An empty content makes an empty file (for `py.typed`), and any other content ends with one newline.

A batch can carry **non-file things too**: an apply script is a file in the batch (`apply_tests_4.py`) and the author runs it after creating the files.
The names of batches and scripts are agreed in [the agreement](README_GUIDE_COLLABORATION.md#names-that-do-not-repeat).

[▲ Back to top](#-table-of-contents)

---

## The change: an apply script

When a file must change, the reply is **an apply script**, not a new file. Template: [`apply.py.tmpl`](../structure/templates/scripts/apply.py.tmpl).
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
* **A whole new file** is not a patch; it goes in a batch.
* **To replace a whole section** of a Markdown file, `SECTIONS` uses the heading and the next `---` line as its limits.
* **Scripts are numbered** (`apply_tests_4.py`) and run in order; the reply says in which order.

*When not:* a file that changes in most of its lines is clearer as a whole file in a batch, **on purpose**: the reply says that it replaces the file.

[▲ Back to top](#-table-of-contents)

---

## The order of a build

A library's tests are written from the inside out, **in the order of its layers** (`LAYERS` in `test_architecture.py`), so that each batch only uses what an earlier batch already tested:

| Batch | Contents | Why here |
|---|---|---|
| 1 | `conftest.py` (the blocks the library needs), then the layers that depend on nothing: constants, annotations, patterns | nothing depends on anything else |
| 2… | **one layer after another, in the order of `LAYERS`**; inside a layer the raisers first (in `_validations/` or wherever the raiser is kept), then the helpers, then the logic, class by class, function by function; rules and actions with their tools | a layer uses only layers that are already tested, and every test that checks a refusal refers to a pinned card |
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
* **`python -B`**, or `__pycache__` deleted, after every edit of the code in the sandbox: a bytecode file written in the same second can hide the change.
* **The shims are written from the READMEs**, so a failure may be the shim's and not the library's; the reply says which.
* **What it never shows:** the real tools, the real messages, branch coverage, the other systems. It is never reported as "the tests pass".

The reply says plainly which of these were done. **The author's run is what proves the tests.**

[▲ Back to top](#-table-of-contents)

---

## Starting a library: the hand-over

For a new library the author hands over, in one thread, only these:

1. **This guide** (a zip of the guide folder and the `templates/`).
2. **The filled-in brief** ([`TESTS_BRIEF.md.tmpl`](../tests/templates/TESTS_BRIEF.md.tmpl)).
3. **The library's code** (`src/`) and its README.
4. **The README of any testing tool** the library's types are tested with, if it is not in the guide's catalog.

Reading many large files uses up the work budget of a thread, so **one library per thread**, and the guide is uploaded fresh every time: a new thread remembers nothing.

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **A batch for code** (not tests) has the same mechanism, but its order of build and its checks belong to the code guide, not to this one.
* **The batch's marker** is a convention of the script; a content that must contain a marker-looking line has no escape yet.

[▲ Back to top](#-table-of-contents)
