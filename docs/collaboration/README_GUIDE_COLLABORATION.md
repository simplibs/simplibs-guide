# 🤝 Guide: Collaboration, how the author and an AI assistant work together

Status: 🟡 **in use**. Written from the threads in which the guides and libraries of `simplibs` were made, and from the habits that survived them.

The assistant sees only what is handed over in a thread and keeps nothing after it. The author keeps the project and the decisions. This guide is an agreement
about the space between them: what goes in, in what shape an answer comes back, and how a thread ends.
It is a way that has worked, **not a law**: an author who prefers another way says so at the start, and the assistant follows it.

The mechanics (batches, apply scripts, the loop with a run on the author's machine) are in [README_GUIDE_WORKFLOW](README_GUIDE_WORKFLOW.md).
This guide is about the agreement around them.

---

## 🧭 Table of Contents

* [Why an agreement](#why-an-agreement)
* [The start of a thread](#the-start-of-a-thread)
* [One thing at a time](#one-thing-at-a-time)
* [Before a larger change: analysis, decisions, work](#before-a-larger-change-analysis-decisions-work)
* [What needs a talk, and what does not](#what-needs-a-talk-and-what-does-not)
* [A batch is agreed before it is made](#a-batch-is-agreed-before-it-is-made)
* [What a reply delivers](#what-a-reply-delivers)
* [Names that do not repeat](#names-that-do-not-repeat)
* [What was seen and what was not](#what-was-seen-and-what-was-not)
* [The end of a thread: the hand-over](#the-end-of-a-thread-the-hand-over)
* [Threads of a new library](#threads-of-a-new-library)
* [Where the guide leaves freedom](#where-the-guide-leaves-freedom)
* [Long work and breaks](#long-work-and-breaks)
* [Checklist](#checklist)
* [Open questions](#open-questions)

[⬅️ Back to the guide](../README_GUIDE.md)

---

## Why an agreement

* **A new thread remembers nothing.** What is not said again is guessed, and a guess that is wrong costs a round of work.
* **The author applies the files by hand and keeps control.** The structure of the project and the author's own exception classes can differ from what an assistant would assume.
* **An answer that is easy to check is worth more than one that is easy to trust.** The agreement is built so that the author can see what changed, and what was and was not verified, without reading everything.

[▲ Back to top](#-table-of-contents)

---

## The start of a thread

**A good first message says what the thread is for (one piece of work), the language and tone, how to ask questions, and what is attached.**

*Why:* these are the things an assistant would otherwise guess, and they are the same in every thread, so they cost one short message.

*Example:*

> We work on the tests of `simplibs-logger`. Please answer in Czech and write the files in English. A calm, suggesting tone, and no orders.
> At most one question per reply. Attached: the tests guide, the brief, the library's `src/`.

*When not:* a quick one-off question needs no opening.

[▲ Back to top](#-table-of-contents)

---

## One thing at a time

* **Finish what is open before opening the next.** *Why:* two half-done things in a long thread get mixed up, and the author has to remember which is which.
* **In an ordinary talk, at most one question in a reply.** *Why:* several questions cost the author a long answer, and one question with a recommendation can be answered with a word. Before a larger change the decisions come together instead ([the next chapter](#before-a-larger-change-analysis-decisions-work)).
* **A choice comes as options, and each option has its advantages and its disadvantages.** Then a recommendation with the reason, and a default: "if you say nothing, I use the recommendation".
  *Why:* the author can answer with one word, or with silence, and nothing is blocked.
* **A closed question is written down**, and when all of them are closed the work starts, or a hand-over is written for the next thread ([the hand-over](#the-end-of-a-thread-the-hand-over)).
  *Why:* every decision has its reason on record, and the work starts from the decisions and not from the talk.

*When not:* choices that decide each other (one answer changes the next question) can come as a short list in one reply.

[▲ Back to top](#-table-of-contents)

---

## Before a larger change: analysis, decisions, work

**A way that has worked well for a larger change,** such as a review before a release:

1. **Analysis.** The assistant reads the project and lists the findings. It changes nothing.
2. **Write-up.** What is clear is only described, so that the author knows about it. What needs the author's decision
   comes with what it is about, the options with their advantages and disadvantages, and the favourite with its reason.
3. **Agreement.** The author accepts the favourites or writes another view, until nothing is open.
4. **Work.** The assistant makes all the changes on its side, without stopping in between, and hands over one result,
   for example a complete zip, with a list of every change.
5. **What is left.** A question that appeared only during the work is decided in the most careful way and named in
   the reply, as a place that may deserve another look.

*Why:* the preparation answers most questions in advance, and the project is not read again after every reply, which
saves a good part of the budget of a thread.

*When not:* a small fix needs none of this, and an author who wants to check the work batch by batch does so.

[▲ Back to top](#-table-of-contents)

---

## What needs a talk, and what does not

**The assistant works on its own where the answer is clear, and asks where the author may have a reason it cannot see.**

| Done and listed in the reply | Asked first |
|:--|:--|
| a proven fault with one obvious fix, a typo, a broken link, an outdated example, tests of an agreed change | a change of behaviour, of public names or of the meaning of a rule; removing something; a change that reaches every library (copied templates, new checks) |

A departure of a library from the guide that its notes explain is left as it is. One without an explanation is asked
about (*is this intended?*) and not "corrected". An audit changes nothing.

*Why:* the guide is a collection of ways that have worked, not a law, and the next author may have reasons of their own.

[▲ Back to top](#-table-of-contents)

---

## A batch is agreed before it is made

**Before a batch, the assistant says what it will contain and whether anything is still needed from the author** (a file, a decision).

*Why:* a large batch that depends on a missing file is work thrown away, and in a long thread it is also a good part of the budget.

*When not:* a small fix needs no agreement; the list of changes in the reply is enough.

[▲ Back to top](#-table-of-contents)

---

## What a reply delivers

* **The form of delivery is the author's choice, per thread or per batch**; the guide recommends, it does not forbid
  any form. The usual ones are: an **`apply_*.py` script** (small edits, documentation), a **`# >>> path` batch** (new
  or heavily rewritten code and tests), a **zip of only the changed files** (with the list of changes, and a diff next
  to it if the author wants one), and a **complete zip** of the folder when many files change and there is no reason
  to do it otherwise. *Why:* the author applies the work by hand, and a project differs from what the assistant may
  assume, so what suits the day is decided by the one who applies it. *The idea behind it:* the author can always see
  what moved, whatever the form. When many files of an existing library change, a zip saves copying them one by one
  ([the correcting chapter](README_GUIDE_WORKFLOW.md#correcting-an-existing-library-audit-package-apply)).
* **A full list of all changes** (the file, what changed, why). *Why:* the author can review the work without opening every file.
* **New and heavily rewritten files as a numbered batch, small edits as a numbered apply script.** The mechanics are in [the workflow](README_GUIDE_WORKFLOW.md#the-batch-many-files-in-one-text).
* **Observations and deviations from the guide**, each with its reason ([what a reply contains](README_GUIDE_WORKFLOW.md#what-a-reply-contains)).

*When not:* an explanation or an answer to a question is just text; it needs neither a batch nor a list.

[▲ Back to top](#-table-of-contents)

---

## Names that do not repeat

* **A batch is `<topic>_batch_NN.txt`** (`tests_batch_03.txt`), **an apply script is `apply_<topic>_<N>.py`** (`apply_tests_4.py`).
* **The number grows through the work and is not used twice,** also across threads of the same work.

*Why:* two batches under one name overwrite each other, and the one that is lost cannot be recovered from the reply. It has happened: five batches of one thread had to be rebuilt from the text of the replies.

*When not:* a throw-away script that is used once and deleted can have any name.

[▲ Back to top](#-table-of-contents)

---

## What was seen and what was not

**A report says what was read and what was verified, in plain words:** "read in full", "only skimmed", "not seen", "the dry run passed", "not run".

*Why:* a confident sentence about something the assistant has not seen is the most expensive kind of mistake, because nobody checks it.

**When a hand-over document and an attached file disagree, the file wins.** The assistant says so, and the document is corrected.

*Example:* "The hand-over says the manifest is in `templates/`; the zip has it in `structure/`. I used the zip."

*When not:* a remark that is obvious from the work itself (a file the assistant just created) needs no mark.

[▲ Back to top](#-table-of-contents)

---

## The end of a thread: the hand-over

A long thread gets dearer with every message, because everything in it is read again. A better way than carrying the transcript is to **finish a piece of work, write a hand-over document, and start a new thread with it as the first message.**

A hand-over holds:

* what is **done** (✅), **proposed** (🟡) and **not started** (❌), each marked as seen or not seen;
* the **open decisions**, each with its options and a recommendation;
* **how to work with the author:** this agreement in a few lines;
* **what to attach** in the next thread, and nothing more: large files are read at the cost of the thread's budget, so attach only what the next piece of work needs.

*When not:* a short thread that stays on one piece of work needs no hand-over.

[▲ Back to top](#-table-of-contents)

---

## Threads of a new library

A new library is made in three threads, **one after another**: **code** (the content of `src/`), **tests**, and **documentation with the upload** (the README, `docs/`, the project files, the CHANGELOG, a check of all the files, and the upload at the end).
Each gets only its own parts of the guide and a brief: [`CODE_BRIEF`](../code/templates/CODE_BRIEF.md.tmpl), [`TESTS_BRIEF`](../tests/templates/TESTS_BRIEF.md.tmpl) and [`DOCS_BRIEF`](../readme/templates/DOCS_BRIEF.md.tmpl).
What to attach to which thread is in [the table of the guide](../README_GUIDE.md#a-library-in-three-threads). A thread opens with a [first message](templates/FIRST_MESSAGE.md.tmpl) and ends with a [hand-over](templates/HANDOVER.md.tmpl).
Reviewing an older library is the case where the whole guide is handed over: the set `guide-set-all.zip` holds it (it serves any work that reads everything).

*Why:* a long thread gets dearer with every message, because everything in it is read again, and one library per thread keeps that reading small. A thread that holds code, tests and documentation at once also tends to finish none of them cleanly.

*When not:* the three threads are a way to save reading, not a rule. A very small library, or work on a library that already exists (bringing an older one in line with the guide, for example), can go through in one thread when the author keeps the pieces apart; the whole guide, or the set for a review, is handed over then, and the order stays the same: code, then tests, then documentation.

*Smoke tests:* when the assistant tries the code in its own sandbox while writing it, what it tried is worth keeping. It goes into the hand-over for the tests, as a short list of what was tried and what came out, so that the tests do not start from nothing. In one thread the same list is the beginning of the tests.

[▲ Back to top](#-table-of-contents)

---

## Where the guide leaves freedom

Where a guide leaves room (how far to split, whether a one-liner is numbered, how long a docstring is), the assistant chooses by the ideas of the guide and says so in one line.
Where an *Open question* applies, or the project has its own exception classes, it asks instead of guessing.

[▲ Back to top](#-table-of-contents)

---

## Long work and breaks

* **Before a long reading, one sentence says what is being read and why.** A reader who hears nothing for a while cannot tell work from a stall.
* **A batch is finished in whole before the reply stops.** Half a batch is two things to keep track of; when the budget of the thread ends first,
  the reply says exactly which part is done.
* **After a break (a renewed budget) the work goes on from the last agreed step**, without reading again what is already known, and the first line says where.
* **Each phase of a long work ends with the files (a zip) and a short state:** what is done, what remains, which commands were not run. A new assistant goes on from it and does not redo the history.
* **Long output of a tool** (tests, scans) is summed up in a line.
* **A whole batch at once** is a good way when the budget is tight: findings first, batches agreed second, nothing changed during the audit. Each batch ends with the tests on a clean copy and, for a new check, a try that breaks the thing and sees the test fail.

[▲ Back to top](#-table-of-contents)

---

## Checklist

* [ ] The first message says the purpose, the language, the tone, how to ask, and what is attached.
* [ ] One thing is open at a time, and an ordinary reply has at most one question; before a larger change the decisions came together.
* [ ] A batch is agreed before it is made, and the assistant says whether anything is still needed.
* [ ] The form of delivery is the one the author chose, and the reply lists every change.
* [ ] Batches and apply scripts are numbered, and a number is not used twice.
* [ ] The report says what was seen and what was verified.
* [ ] Before a long reading one sentence says what is read; a batch is finished in whole, or the reply says which part is done.
* [ ] A piece of work ends with a hand-over, not with a transcript.

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **A batch for code** has the same mechanism as for tests, but the order of its build belongs to the code guide ([README_GUIDE_WORKFLOW](README_GUIDE_WORKFLOW.md#open-questions)).

[▲ Back to top](#-table-of-contents)

---
