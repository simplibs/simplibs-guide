# 🧭 Guide: The Main README

Status: ✅ the skeleton, the badges, the links and the About block are settled.
🟡 Provisional: the catalog of optional sections ([below](#optional-sections)) and the length of a README
([open questions](#open-questions)).

How the main README of a simplibs library (`README.md` in the repository root) is built, what each part is
for, and why. It is written from the eight newest READMEs (`simplibs-style` … `simplibs-extractor-python`);
the older ones are measured against it in `AUDIT_MAIN_READMES.md`.
The helper READMEs in `docs/` have their own guide; this one only says how the main README points to them.
Like the other guides it is a direction and not a law: a word like *must* below means the default that has worked and the reason for it, and a good reason to do otherwise is a decision, not a mistake.

---

## 🧭 Table of Contents

* [How to use this guide](#how-to-use-this-guide)
* [What the main README is for](#what-the-main-readme-is-for)
* [The four ground rules](#the-four-ground-rules)
* [The skeleton](#the-skeleton)
* [Section by section](#section-by-section)
* [Domain sections: two shapes](#domain-sections-two-shapes)
* [Optional sections](#optional-sections)
* [Three kinds of library](#three-kinds-of-library)
* [How the text is written](#how-the-text-is-written)
* [Checklist](#checklist)
* [The examples](#the-examples)
* [Open questions](#open-questions)

---

## How to use this guide

**Who wins when two sources disagree: the guide wins.** The examples in `examples/` are illustrations
of the rules, not authorities. Where an example differs from the guide, the difference is listed in
[The examples](#the-examples) and the guide is right. An old README that is not in `examples/` is
not a model.

**To write a main README** you need, besides the code of the library:

1. this guide,
2. [`README_MAIN.md.tmpl`](../../src/simplibs/guide/templates/files/README_MAIN.md.tmpl) — the skeleton to fill in,
3. [`ABOUT_SIMPLIBS.md`](../../src/simplibs/guide/templates/files/ABOUT_SIMPLIBS.md.tmpl) — the closing block, pasted unchanged,
4. the example that is closest to the library ([which one](#the-examples)).

Every rule below has a reason. When a case is not covered, decide by the reason, not by the nearest example.

**Write the main README last**, after the helper READMEs ([the order of writing](README_GUIDE_HELPER_READMES.md#order-of-writing-and-the-checks)):
its tables, counts and links come from what already exists.

---

## What the main README is for

One job: **a person who has never seen the library can start using it after reading it.** It is also the
page that PyPI shows, so it is the first and often the only page a user reads. Everything that is a reference
(every parameter, every error, the code under the hood) lives in the helper READMEs in `docs/`; the main README
teaches the idea, shows the library working, and says where the detail is.

*Why this split:* a reader who wants to decide "is this for me?" needs five minutes and a few examples;
a reader who uses the library daily needs the exact parameters. One page cannot serve both without being
too long for the first and too thin for the second.

---

## The four ground rules

These hold for every main README without exception.

### 1. Every link is a full internet address

Links to helper READMEs, to the licence and to other libraries are complete URLs:

```markdown
➡️ [README_TEXT_REMOVE](https://github.com/simplibs/simplibs-text/blob/main/docs/logic/README_TEXT_REMOVE.md)
**[`simplibs-file`](https://pypi.org/project/simplibs-file/)** — text and bytes on disk
```

*Why:* the same file is shown on GitHub **and** on PyPI. PyPI freezes the README at release time and
does not know the repository, so a relative link (`docs/README_X.md`) works on GitHub and is dead on PyPI.
The only links that are not full addresses are in-page anchors (`#…`), and the main README needs none.

### 2. Four badges, in this order, exactly

```markdown
[![PyPI](https://img.shields.io/pypi/v/simplibs-<NAME>)](https://pypi.org/project/simplibs-<NAME>/)
[![Python](https://img.shields.io/badge/python-3.11%2B-blue)](https://www.python.org/downloads/)
[![Licence](https://img.shields.io/badge/licence-MIT-green)](https://github.com/simplibs/simplibs-<NAME>/blob/main/LICENSE)
[![tests](https://github.com/simplibs/simplibs-<NAME>/actions/workflows/tests.yml/badge.svg)](https://github.com/simplibs/simplibs-<NAME>/actions)
```

*Why four:* the version and the Python requirement answer "can I install it?", the licence answers
"may I?", the tests badge answers "does it work, on which systems?". The same four everywhere means a
reader learns to read one block. Only `<NAME>` changes. The Python badge says what
`requires-python` in `pyproject.toml` says. The `tests` badge needs `.github/workflows/tests.yml`
([README_GUIDE_STRUCTURE](../structure/README_GUIDE_STRUCTURE.md#44-testsyml-and-the-tests-badge)); add the badge in the same
change as the workflow, otherwise it shows a broken image.

### 3. The About block is pasted, never rewritten

Everything from `## ☯️ About simplibs` to the end of the file is the content of
[`ABOUT_SIMPLIBS.md`](../../src/simplibs/guide/templates/files/ABOUT_SIMPLIBS.md.tmpl), character for character.

*Why:* it is the one place that speaks for the whole ecosystem. If it is edited in one library it is
different in each, and no reader can tell which version is true. A single source file makes a change one
edit followed by one paste. (On 21 November 2026 it was identical in 20 of the 21 READMEs; `simplibs-object` still had an older text.)

### 4. The headings of the sections are stable

Every `##` heading is the target of "⬅️ Back to main README" links in the helper READMEs, and the anchor is
made from the heading text. Rename a heading and every helper that points to it breaks silently.

*Rule:* a heading is changed only together with the helper READMEs that link to it, and
`simplibs-guide check` should report no `link-broken` afterwards.

---

## The skeleton

Order is fixed. **Req** = every README has it; **If** = only when the condition holds; **Opt** = free choice.

| # | Part | | Condition / note |
|---|------|-|------------------|
| 1 | `` # <emoji> `simplibs-<NAME>` `` | Req | one emoji, one space, the name in backticks |
| 2 | The four badges | Req | [ground rule 2](#2-four-badges-in-this-order-exactly) |
| 3 | The promise — one bold sentence | Req | |
| 4 | The introduction paragraph | Req | |
| 5 | The opening snippet | Req | |
| 6 | The relation note (`>`) | If | a sister library, or an add-on's parent |
| 7 | `---` | Req | a line between every two `##` sections |
| 8 | `## 🧭 The Core Philosophy` | Req | |
| 9 | `## 📦 Installation` | Req | |
| 10 | `## 🚀 Quick Start in 60 Seconds` | Req | four levels |
| 11 | A concept section | Opt | when one picture explains the library (the six phases of the extractor) |
| 12 | `## 🛠️ Architecture & Package Structure` | Req | |
| 13 | The central class section | If | the library hangs on one class |
| 14 | Domain sections *or* `## 📖 Quick Reference` | Req | [two shapes](#domain-sections-two-shapes) |
| 15 | Notes sections | Opt | [catalog](#optional-sections) |
| 16 | `## 📚 Documentation` | If | the domain sections do not link every helper README |
| 17 | `## ⚠️ Exceptions` | Req | |
| 18 | `## 🔗 Related libraries` | Req | |
| 19 | `## ☯️ About simplibs` … to the end | Req | [ground rule 3](#3-the-about-block-is-pasted-never-rewritten) |

*Why a fixed order:* the main READMEs of different libraries are read one after another. If the same
part is always in the same place, a reader finds "what do I install?" or "what can go wrong?" without reading.

---

## Section by section

### 1–2. Title and badges

`` # ✂️ `simplibs-text` ``. The emoji is the library's own (today two pairs collide — `sentinels`/`validate` and `object`/`regex` —
see [open questions](#open-questions)). Keep a space after it: `` # 🎯`simplibs-exception` `` is
rendered, but it is the only such deviation among the 21 files.

### 3. The promise

One bold sentence that says what the reader gets. Short, concrete, no adjectives that cannot be tested.

> **One text in, one text out — small steps you can trust, and chain.**
> **A logger that works the moment you create it.**

*Why:* it is the sentence that stays after the page is closed, and the one a search result shows.
A good test: could it stand as the `description` of `pyproject.toml`? (It does not have to equal it.)

### 4. The introduction paragraph

What the library is, the one central idea, what the reader gets. Three to six sentences. **No list of
features:** a list says what exists, the paragraph says why it is one library.

### 5. The opening snippet

Three to six lines that show the library at its best, with a comment on the interesting lines. The
results are written as `# -> value` ([the conventions](README_GUIDE_HELPER_READMES.md#example-conventions)). It should run as it stands.
A library with a command line may open with a `bash` block followed by a `python` block; each runs as it stands.

*Why:* a reader who reads nothing else should still see the library do something. The snippet is not
a tutorial (that is the Quick Start); it is the shop window.

### 6. The relation note

A `>` block of two to four lines, when one other library defines the context: a sister (`text` ↔ `file`:
one changes text, the other moves it to and from disk) or a parent (an add-on and the library it extends).
For an add-on it also says how it is found (`pip install` is enough; the entry point does the rest).

### 8. 🧭 The Core Philosophy

Three parts:

1. **A paragraph about the usual way** and the traps in it, ending with
   "`simplibs-<NAME>` takes those traps seriously:".
2. **Five to nine bullets.** Each starts with a bold principle of a few words and a period, then one or
   two sentences of what it means in practice. When the library is layered, the last bullet is
   **Layers that only look left.** with the order of the layers.
3. **A closing snippet** (recommended) that shows a principle in action, usually a refused call
   with `# -> raises: <why>`.

*Why:* this is where the author's way of thinking is stated. The bullets are the reasons behind decisions
the reader will meet later, so that "why is it strict?" is already answered when the reader asks.
More than about nine bullets is a sign that two of them are one.

### 9. 📦 Installation

````markdown
```bash
pip install simplibs-<NAME>
```

Requires Python 3.11+. Runtime dependencies (installed automatically): [`simplibs-exception`](…) (the
error cards), [`simplibs-validate`](…) (`@validate_call`)…
````

* **The dependencies are exactly the ones in `pyproject.toml`**, each with *what it is used for*. If the
  library has one, the sentence is "The only runtime dependency (installed automatically) is …".
* A breaking change that a person upgrading must know about goes here as a `> ⚠️ **Migration note …**`
  block (as `simplibs-exception` does).
* An add-on or a command-line tool also says here how it is started (`simplibs-extractor`, `python -m …`).

### 10. 🚀 Quick Start in 60 Seconds

**Four levels**, `### Level N: <what it shows>`. Each level runs **on its own** (its own imports), has
four to ten lines, and writes results as `# -> value`. The levels rise:

| Level | Shows | Seen in |
|-------|-------|---------|
| 1 | the simplest thing that works | plain functions · presets · "take away, keep, number" |
| 2 | the next option or variant | rules as filters · any color · patterns, literal or regex |
| 3 | the next layer of the library | actions · settings · characters and naming styles |
| 4 | safety, one's own definitions, or the pipeline | safety helpers · define your own · actions and ready-made chains |

*Why four:* three is thin for a library with layers, five is no longer "60 seconds". A library that
honestly has only two ideas may have fewer levels — there is no need to pad to reach four.
*Why every level is self-contained:* readers copy one block, not a story.

### 11. A concept section (optional)

A short section placed after the Quick Start when one picture explains the whole library:
`Select ──► Read ──► Transform ──► Render ──► Write ──► Report` with a table of what each phase does
and never does. Use it when the reader would otherwise have to assemble that picture from the domains.

### 12. 🛠️ Architecture & Package Structure

A tree of `src/simplibs/<IMPORT>/`, a short comment after `◄──` on each folder, then one paragraph
that says **what the root exports and what must be imported from a folder**, with a three-line example:

```python
from simplibs.text import remove_matches, keep_line_range, Pattern   # functions and types
from simplibs.text.actions import RemoveMatches                      # actions
from simplibs.text.presets import COMPACT                            # ready-made chains
```

*Why:* the root exports functions and types only; `rules`, `actions`, `presets` are separate domains
imported through their own folder, so that "a function and an action are different kinds of thing" is
visible on the import line. The reader must know this before the first import.

### 13. The central class section

`` ## 🏛️ The `StyleDefiner` Class ``. For a library that hangs on one class: a stub of the class
(signature and the properties, with a comment on each), a table of "what the constructor accepts" or
"what calling does", and a link to the helper README. Used by `style`, `rules`, `actions`, `regex`, `markdown`.

**A library of definitions** (a catalogue of types or patterns) has no functions to list. Its table is one row per family,
`Types | Count | What it covers | Reference`.

### 17. ⚠️ Exceptions

One paragraph, then a table that lists **every** error of the library (the same names that are in the
code and in the helper READMEs; a check compares them; see the open question at the end).

The paragraph says: the library defines no exceptions of its own, or which it defines; that every
error is a structured [`simplibs.exception`](https://pypi.org/project/simplibs-exception/) card; and the
way the error names are formed, and the mark if the library has one (its own or the one of the library it extends), with what it does not
catch (a missing or extra argument, an error raised in a function of the user). It describes what the code really does:
a library that does not pass the mark to its decorators says that their refusals do not carry it.

**Shape A — the library names its cards** (the usual one):

| Error name | Class | Wraps | Raised when |
|------------|-------|-------|-------------|
| `TEXT_SPAN_INVALID` | `ParamError` | `ValueError` | A span of `remove_spans` does not satisfy `0 <= start <= end <= len(text)` |

**Shape B — the library is described by the classes it raises** (used when errors come from the shared
exception tree and have no names of their own, as in `simplibs-path`):

| Exception | Raised when |
|-----------|-------------|
| `NotFoundError` | A required path does not exist |

**Shape C — the library has no exceptions of its own** (it passes on what the libraries below it raise, as `simplibs-extractor-css` does).
The paragraph says so in one sentence, and the table is the second one, `Situation | How it is reported`: a refused parameter → the
card of the library below, a file that cannot be processed → a warning (`UserWarning`) and the text unchanged, and so on.
**A warning is not an exception**: it belongs in this table and not in a list of errors. A library with a single card of its own
(`ParamError` in `simplibs-extractor-html`) uses Shape A with one row and the second table beside it; Shape A may carry a column
`Raised by` when the reader must know which function raises.

Optional, after the table: *what is an exception and what is not* (a second table `Situation | How it is
reported`), when the library has outcomes that look like errors but are reported another way.

*Why every error is listed:* a user who catches an error needs its name and its meaning at one place; the
check that the list is complete is mechanical, so it is made.

### 18. 🔗 Related libraries

```markdown
* **[`simplibs-file`](https://pypi.org/project/simplibs-file/)** — text and bytes on disk; …
```

Each entry says what the other library does **here**, not what it is in general. Sister and parent first,
then the libraries this one depends on; **every dependency from Installation appears**.

---

## Domain sections: two shapes

A domain section describes one folder of the package and links to its helper README. Two shapes exist;
a library uses **one** of them throughout. The default is the first.

### Shape 1 — one layer (the default)

```markdown
## 🧹 `logic/remove/` — Take something away

<One to three sentences: what the folder is, and the one rule worth knowing before the table.>

| Function         | Description / Parameters                                                  |
|------------------|---------------------------------------------------------------------------|
| `remove_matches` | Removes every match of a pattern (`text`, `pattern`, `flags=0`).           |

➡️ [README_TEXT_REMOVE](https://github.com/simplibs/simplibs-text/blob/main/docs/logic/README_TEXT_REMOVE.md)

---
```

* The heading is ``<emoji> `<folder>/` — <what it does, in a few words>``.
* The table is **complete**: every public name of the folder. Its columns are `Function | Description / Parameters`,
  `Class | …`, `Type | Description`, `Preset | Chain`, `Constant | Description` — the first column is what the
  folder contains.
* A description is one sentence with a full stop; the parameters follow in parentheses, required ones
  first, defaults written as `flags=0`, keyword-only ones introduced by `keyword-only:`.
* The link appears **once**, below the table. A folder whose elements each have a helper README (several folders such as `core/`, `exceptions/`, `modes/`) has **one link per helper**, each in its own paragraph with a blank line between them: two trailing spaces for a line break are lost in editors, and a single newline is no break on GitHub or PyPI.
* A **large family** (about fifteen names or more: thirty constants, thirteen profiles) is shown as its **groups with their counts**
  (*thirty constants in six groups*) and the complete table stays in the helper README. The main README is a map; it is not
  made longer by a list that the helper README already has in full.

*Why:* the main README stays a map — every name is findable, nothing is explained twice. The explanation
is in the helper README, one click away.

### Shape 2 — two layers (when the domains are ideas to understand)

First a **story section** per domain — a heading in words (`## 🙋 Prompts — Ask a Person`), a short
paragraph, a three-line example, the link — and then one `## 📖 Quick Reference` with a `###` heading and
a table per domain, each followed by the link again.

*Why the link twice:* a reader arrives either from the story or from the reference, and each should be
able to go on from where they are. Use this shape only when a domain needs a story before its table:
`simplibs-cli` and `simplibs-logger` do (what a prompt is, what a handler is); `simplibs-text` does not.

### Standard domain names

Where a library is layered as most of them are, the folders keep these names and headings:

| Folder | Heading |
|--------|---------|
| `rules/` | `` ## 📐 `rules/` — Rules for <what> `` |
| `actions/` | `` ## ⚙️ `actions/` — Pipeline steps `` |
| `presets/` | `` ## 🧩 `presets/` — Ready-made chains `` |
| `annotations/` | `` ## 🏷️ `annotations/` — Types for your signatures `` |
| `testing/` | `` ## 🧪 `testing/` — Test your own … `` |
| `logic/` | `` ## 🔧 `logic/` — <What the steps do> `` |
| `logic/templates/` | `` ## 🧾 `logic/templates/` — <What the templates do> `` |
| `profiles/` | `` ## 📋 `profiles/` — The <n> profiles `` |
| `file_rules/` | `` ## 📐 `file_rules/` — Which files are worth <doing what> `` |
| `constants/` | `` ## 🔖 `constants/` — <What the constants are> `` |
| `plugin/` | `` ## 🔌 `plugin/` — The meeting point with <the parent library> `` |

*Why:* a reader who knows one simplibs library finds the same headings in the next one. The
`actions/` section states that actions are a separate domain, imported through their own folder, and
that predicates have no action (a `Rule` is already a valid step).

*One emoji, one meaning:* inside one README every emoji of a `##` heading is used once, and the emoji of the standard
domains above are reserved for them (🔌 belongs to `plugin/`, 🧩 to `presets/`). A small `annotations/` and a small
`constants/` may share one heading, `` ## 🔖 `annotations/` and `constants/` ``. `file_rules/` shares 📐 with `rules/`
because the two do not occur in one library; where they would, `file_rules/` takes 📏.

**A sub-folder of a domain** (`logic/templates/`) gets a section of its own after the section of its parent, with the heading
`` ## 🧾 `logic/templates/` — … ``; its helper README stands in the folder of the parent
([where things live](README_GUIDE_HELPER_READMES.md#the-mirror-principle)).

---

## Optional sections

🟡 Provisional catalog. Notes sections go after the last domain section and before `⚠️ Exceptions`;
the author's note goes right before `🔗 Related libraries`.

| Section | Use when | Seen in |
|---------|----------|---------|
| `## 🪟 Platform Notes` / `Terminal Notes` | the library behaves differently across systems or terminals, and the reader must know where | path, file, style |
| `## 🌍 <Operational notes>` (`Pipes, CI and Ctrl+C`, `Streams, Colors and Files`) | the library meets the outside world: pipes, signals, files, the environment | cli, logger |
| `## 📚 Documentation` | the main README cannot link every helper README from a domain section (the domains are explained by phases or ideas, and helpers are many) | extractor and its add-ons |
| `## 🚧 Design Status` | part of the design is deliberately unfinished and the reader should know it | patterns |
| `## 🎯 A Note on Scope` | the reader will look for what the library does **not** do | randomize |
| `## 🔭 About the library, from the author's point of view` | the history or the intent explains the shape of the library | sentinels, validate, object |

*Why `📚 Documentation` is not "whenever there are many helpers":* `simplibs-text` has ten helper READMEs,
but each of its domain sections already links its own, so an index would repeat the page. The extractor's
README is organized by phases and tasks, so many of its helpers have no domain section of their own and need an index
(a table `Reference | What it describes`, with short names such as `LOGIC`, `PROFILES`).

---

## Three kinds of library

The skeleton is the same; what differs is what stands in the middle.

| Kind | The middle of the page | Examples |
|------|------------------------|----------|
| **Domains** (most libraries) | domain sections in the shape of [Shape 1](#shape-1--one-layer-the-default) | text, path, file, serialize |
| **One class** | the central class section, then a `📖 Quick Reference` | style, rules, actions, regex, markdown |
| **An add-on** to another library | the relation note says whose add-on it is and how it is found; a `🔌 plugin/` section; `📚 Documentation` | extractor-python, extractor-javascript |

**An add-on built on other add-ons** (`simplibs-extractor-html` stands on the JavaScript and the CSS add-on): *Installation* lists them,
*Related libraries* says what each does here, and the section of the presets has a short note *A note on the other add-ons*.

**An add-on with profiles** ends the section of its profiles with *A profile of your own*: the few lines of `register_all` and of the
entry point, and two links — [`README_EXTRACTOR_PLUGINS`](https://github.com/simplibs/simplibs-extractor/blob/main/docs/README_EXTRACTOR_PLUGINS.md) (how an add-on is found and how profiles are named) and
[`README_EXTRACTOR_TESTING`](https://github.com/simplibs/simplibs-extractor/blob/main/docs/README_EXTRACTOR_TESTING.md) (`assert_profile`, which tests a profile in one call). Every profile of the add-on is tested with it.

---

## How the text is written

* **Present tense, active voice, short sentences.** "A step that finds nothing returns the very same
  text." No "can be used to", no "simply".
* **A bold lead for every principle**, then the explanation. The reader who scans reads only the bold.
* **Why, not only what.** If a decision has a reason, a clause says it. This is the one habit that
  separates these READMEs from the usual list of features.
* **Examples show results**: `# -> 'A.B\n'`, and refused calls `# -> raises: <why in a few words>`.
* **Every number is checked** against the code: "sixty-two presets", "56 codes", "thirteen actions". A
  count that is no longer true is worse than none.
* **Emoji only in headings and at `➡️`.** One emoji per heading, the same one for the same section in every library.
* **Wrapping:** prose is wrapped at about 100 characters; tables and code are not.
* **Line breaks:** lines that follow each other are shown as one. Where each is meant to stand alone, a list is usually
  the best form. Otherwise the line ends with a backslash (`\`), which can be seen and which no editor removes; two
  spaces work too, but are easily lost when an editor trims the ends of lines.
* **Files:** LF line endings, one newline at the end, no trailing `[▲ Back to Top]` — the main README
  ends with the About block.

---

## Checklist

- [ ] Four badges, the exact text, `<NAME>` replaced everywhere; the tests workflow exists.
- [ ] The promise is one bold sentence; the introduction has no feature list.
- [ ] The opening snippet and every Quick Start level run as written (they were run).
- [ ] Core Philosophy: a paragraph, five to nine bold-lead bullets, a closing snippet.
- [ ] Installation: `Requires Python 3.11+` and the dependencies of `pyproject.toml`, each with its purpose.
- [ ] Quick Start: four levels, each self-contained.
- [ ] Architecture: the tree matches the folders; the import example shows the root and one folder.
- [ ] Every folder of the package has a domain section (or a row in the Quick Reference) with a **complete** table.
- [ ] Every link to `docs/` is a full GitHub URL; every link to another library is its PyPI URL.
- [ ] Exceptions: every error name of the code is in the table, and no other.
- [ ] Related libraries: every dependency appears.
- [ ] Every count in the text equals the code.
- [ ] The About block equals `ABOUT_SIMPLIBS.md`.
- [ ] `simplibs-guide check` reports no `link-broken`.

---

## The examples

The four files in [`examples/`](examples/) are real, current READMEs. Take the one closest to the library;
where it differs from this guide, the guide wins.

| Example | Shows | Where it differs from the guide |
|---------|-------|---------------------------------|
| [`EXAMPLE_TEXT.md`](examples/main_readmes/EXAMPLE_TEXT.md) | **the reference**: Shape 1 domain sections, Shape A exceptions, `actions/`, `presets/`, `annotations/` | none known |
| [`EXAMPLE_CLI.md`](examples/main_readmes/EXAMPLE_CLI.md) | Shape 2 (story sections + Quick Reference), operational notes | the exceptions table has the column `Card` where the guide has `Class` |
| [`EXAMPLE_STYLE.md`](examples/main_readmes/EXAMPLE_STYLE.md) | the central class section, terminal notes, a Quick Reference without story sections | the exceptions table has no `Class` column (every error is a `ParamError`); the domains use `Quick Reference` and no story sections |
| [`EXAMPLE_EXTRACTOR_PYTHON.md`](examples/main_readmes/EXAMPLE_EXTRACTOR_PYTHON.md) | an add-on: the relation note, `🔌 plugin/`, `📚 Documentation`, the second exceptions table | none known |

The READMEs that predate this guide are not models; `AUDIT_MAIN_READMES.md`
lists what each of them lacks.

---

## Open questions

Things seen but **not decided**:

* **The length.** The newest READMEs are 20–27 KB, the extractor 38 KB. There is no hard limit; the soft rule is the one under
  Shape 1 (a large family is shown as groups with counts, the full table is in the helper README). Whether a fixed limit is needed
  is not decided.
* **Line endings** are LF for the whole repository, which `.gitattributes` enforces
  ([README_GUIDE_STRUCTURE](../structure/README_GUIDE_STRUCTURE.md#42-gitattributes)); the rule above assumes LF.
* **`[▲ Back to Top]` at the end.** The older READMEs have it, the newer do not; this guide follows the newer.
  Say so if the older practice should return.
* **The emoji of a library** has no registry; `sentinels` and `validate` both use ⚖️, `object` and `regex` both 🧬.
* **The check tool.** `simplibs-guide check` follows the links (`link-broken`); it does not yet check the badges, the counts or the About block
  (the audit does, with a script that is not part of the guide yet).
