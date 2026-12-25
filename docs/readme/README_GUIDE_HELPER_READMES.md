# 🧭 Guide: Helper READMEs

Status: ✅ the mirror principle, the two kinds of helper README and the card family are settled.
🟡 Provisional: a named variant for extension-point READMEs ([open questions](#open-questions)) and the exact wording of the lighter cards.

How the **helper READMEs** of a simplibs library (`docs/…`) are built, what each part is for, and why. The main
README has [its own guide](README_GUIDE_MAIN_README.md); this one covers everything the main README links to.

---

## 🧭 Table of Contents

* [How to use this guide](#how-to-use-this-guide)
* [What a helper README is for](#what-a-helper-readme-is-for)
* [The mirror principle](#the-mirror-principle)
* [Two kinds of helper README](#two-kinds-of-helper-readme)
* [The README with contents and cards](#the-readme-with-contents-and-cards)
* [The card](#the-card)
* [The README of a single element](#the-readme-of-a-single-element)
* [The overview README](#the-overview-readme)
* [Pieces every helper README shares](#pieces-every-helper-readme-shares)
* [Example conventions](#example-conventions)
* [Order of writing and the checks](#order-of-writing-and-the-checks)
* [How the text is written](#how-the-text-is-written)
* [Checklist](#checklist)
* [The examples](#the-examples)
* [Open questions](#open-questions)

---

## How to use this guide

**This is inspiration with a structure, not a law.** Words like *rule* or *must* below mean "the default that has worked
and the reason for it". Every point can be crossed in either direction when a situation asks for it; what matters is
that the reader can still find their way, and that the crossing is a decision, not an accident.

**When this guide and an example differ,** think about the reason. The examples are real READMEs and each carries
the accidents of its time; the guide is the attempt to keep what is good in them. If the example is better, that is a sign
the guide should change — say so.

An example in the guide is a **real README of a real library**, copied after the checks of that library have passed, not a text written for the guide (a text written for a guide drifts from the code it describes). `EXAMPLE_SINGLE_EXCEPTION_RAISE_LOCATION_OFFSET.md` is the exception: it was written for the guide and has drifted from the real decorator, so it is to be replaced by the README that `simplibs-exception` ships for it.

**To write a helper README** you need the code of the domain, this guide, and the template that fits:

| You are writing | Take |
|---|---|
| a README for a folder of several elements (functions, a class, presets, constants, annotations, rules, actions) | [`README_HELPER_CARDS.md.tmpl`](templates/helper_readmes/README_HELPER_CARDS.md.tmpl) + [`CARD_VARIANTS.md.tmpl`](templates/helper_readmes/CARD_VARIANTS.md.tmpl) |
| a README for one distinctive element | [`README_HELPER_SINGLE.md.tmpl`](templates/helper_readmes/README_HELPER_SINGLE.md.tmpl) |
| (rarely) an overview of a folder that has several READMEs | the skeleton in [The overview README](#the-overview-readme) |

The links inside the files of [`examples/`](examples/) point to where those files live in their repositories, so inside this
folder they do not resolve. That is expected.

---

## What a helper README is for

One job: **to be the full reference of one part of the library** for the reader who has decided to use it and wants the
detail — every parameter, every error, the code under the hood. The main README teaches the idea and shows the
whole; the helper README answers "what exactly does this do?". It may therefore be long.

*Why long is acceptable:* the reader of a helper README has already chosen to be there. What they need is not to be spared
detail, but to find the right piece quickly. That is the second purpose of everything below — the headings, the tables, the
cards: they are **visual anchors**. The brain orients in a page by shapes it recognises (a table here, a bold lead there)
before it reads a word, and a page without such anchors is a monolith that is tiring to enter. This is the same
dyslexia-friendly idea the library is built on, applied to documentation.

**Tables are therefore an equal partner of the prose and the cards, not a substitute.** A table gives an overview at a glance,
a card gives the detail; most pages are best with both (a table of the functions at the top, a card for each below).

---

## The mirror principle

**The README tree mirrors the code tree.** Tests mirror the code folder by folder, and so can the documentation: for each
domain of the code there is one README, and when the domain has sub-domains, sub-READMEs. Imagine the main README, which
describes the areas of the library, and each area getting its own page.

```
src/simplibs/path/                       docs/
├── actions/                             ├── README_ACTIONS.md
├── annotations/                         ├── README_ANNOTATIONS.md
├── logic/                               ├── logic/
│   ├── checks/                          │   ├── README_CHECKS.md
│   ├── ensure/                          │   ├── README_ENSURE.md
│   ├── scanners/                        │   ├── README_SCANNERS.md
│   └── transformers/                    │   └── README_TRANSFORMERS.md
└── rules/                               └── README_RULES.md
```

*Where things live:* the domains tied closely to the earlier libraries (`actions/`, `annotations/`, `rules/`, `presets/`) are in the
root of `docs/`; the library's **own** logic is in `docs/logic/`, as it is in the code. A library with no second level
(`logger`: `handlers/`, `levels/`, `formatting/` …) keeps every README in the root of `docs/`.
The library of the guides is the one exception: its `docs/` also holds the guides, so the helper READMEs of its code lie one level lower, in `docs/src/` (and `docs/src/logic/` for `logic/`).

*A sub-folder of a domain* (`logic/templates/` beside the other folders of `logic/`) is the first situation of the table below: it has
its own README, `README_TEMPLATES.md`, and the README stands in the folder of its parent (`docs/logic/`), not in a folder of its
own. The main README gives the sub-folder a section of its own, `` ## 🧾 `logic/templates/` — … ``, after the section of its parent.

### Four situations

The mirror is a starting point; these are the cases seen so far and what suited each.

| Situation in the code | What the documentation does | Seen in |
|---|---|---|
| A folder with its own elements | **one README with contents and cards** | `logic/remove` → `README_REMOVE` |
| A folder that only groups (`logic/`) or is private (`_commons/`, `_helpers/`, `_validations/`, `_constants/`, `_types/`, `_tools/`, and every folder inside them) | **no README of its own** | `logic/`, `_common/` |
| Several tiny folders of one kind | **one README** for the group, a table of the members | the six `*_errors/` folders → `README_EXCEPTIONS` |
| A folder of independent, distinctive elements | **a README per element** ([single](#the-readme-of-a-single-element)); optionally an [overview](#the-overview-readme) | `validators/`, `exception/tools/` |

A **class** is a unit of its own when it is large (`SimpleLogger`, `StyleDefiner`): it gets a README with contents and cards,
one card per method or group of methods, named after the class (`README_SIMPLELOGGER`).

### Names

* **File:** `README_<DOMAIN>.md`, upper case. Both forms are right: without the name of the library
  (`README_REMOVE.md`, the one we prefer for a new library) or with it (`README_TEXT_REMOVE.md`); one library keeps one.
  A single element is named after the element (`README_RAISE_LOCATION_OFFSET.md`). The main README is the one exception
  and is just `README.md`. A short name should name the **element** and not a role (`README_ASSERT_EXCEPTION_CLASS` says
  more out of context than `README_CLASS`); it is decided case by case.
* **First line:** `` # <emoji> `<lib>/<folder>` — <Short title> `` (`` # 🎁 `style/presets` — Ready-Made Styles ``); a single element
  uses its path, `` # 🧩 `exception/tools/raise_location_offset` ``.

*For the short form:* file names are read all the time (the file tree, the tabs), a long prefix on every file takes the air
out of a folder, and the library is already named by the folder, the first line and the URL. *For the long form:* the name
is understood on its own, outside its folder.

*A published library keeps its names* unless there is a good reason (a name that is wrong): PyPI freezes the README at the
release, so a rename breaks the links of every published version.
`simplibs-guide check` looks that the links resolve and not at the form of the name, so both forms pass. The files in
`examples/` are real READMEs of their time and keep the names they had.

---

## Two kinds of helper README

| Kind | It describes | Built from |
|---|---|---|
| **Contents and cards** (the usual one) | a domain: a package of functions, a class, presets, constants, annotations, rules, actions | an introduction, notes, a table of contents, one **card** per element, the errors, a link back |
| **A single element** | one element on its own | a tagline, purpose, parameters, principles, the full code, a before/after example, a link back |

*(The main README is the third kind; see [its guide](README_GUIDE_MAIN_README.md).)*

### When an element deserves its own README

Never a requirement, always a preference — and the line can be crossed in both directions. The reasons seen so far:

1. **The element is so distinctive that it does not belong among others.** (`assert_action` among the other asserts.)
2. **It is specific enough that a separate page is better, even though similar elements exist** that could share a file —
   the separation makes it easier to understand and to reuse elsewhere.
3. **It has a lot of surrounding text or data** (a table of eighteen parameters, a long list of principles, several outputs),
   and a page of its own keeps that readable.

A quick test: *would a reader want to read this one without the others?* If yes, and the page would have more than one card's
worth of substance, it is a good candidate. If the elements are small and alike, one README with a card each is clearer.
Both shapes are good; the choice is the author's.

---

## The README with contents and cards

### The skeleton

**Usually** = most READMEs have it; **when** = only if the condition holds; **optional** = a free choice.

| # | Part | | Note |
|---|------|-|------|
| 1 | `` # <emoji> `<lib>/<folder>` — <title> `` | usually | |
| 2 | An introduction (1–2 paragraphs) and the typical import | usually | what the folder holds, in one sentence; then what it contains |
| 3 | A **"which for what" table** | when | the folder has several similar elements (`Who finds, who cuts`) |
| 4 | **Notes** — `## A note on <the one decision a reader would wonder about>` | usually | a few lines each, before the contents |
| 5 | `## 🧭 Table of Contents` + **the link back to the main README** | usually | |
| 6 | **Cards** | usually | one per element ([the card](#the-card)) |
| 7 | `### Errors of this package` | usually | a table, or one sentence if there are none |
| 8 | The link back to the main README, **again at the end** | usually | |

### When the folder is an extension point

A folder the reader builds on — a base class to subclass, a rule or a plugin to write — may open with a short chapter *How to write your own …*:
what to override and what never, what the framework hands in, and then the cards of the tools it offers. It may end with one or two complete worked
examples (the built-in implementations shown as code). This is still a README with cards; a **named variant** waits until a second example shows
what repeats.

### Section by section

**The introduction.** One sentence on the job of the folder, then what it holds, then a three-line import:

```python
from simplibs.text import remove_matches, remove_blank_lines
```

Say here what is true of *every* element of the folder (`Every function takes the text first and returns a new text`);
it saves repeating it on each card.

**The "which for what" table.** When a reader might not know which of several functions to pick, a table that maps the job
to the function is the quickest answer — and a good visual anchor:

| You want to … | Use |
|---|---|
| cut out what a pattern finds | `remove_matches` |
| cut out what lies between two marks | `remove_between` |

**The notes.** Each `## A note on …` is one decision or behaviour that a reader would otherwise wonder about, with its reason,
in three to six lines: why it is immutable, why a strict type, what "empty" means, how lines are split. They stand **before** the table of contents,
so that they are read first. Add one only when there is a real reason; five notes of one sentence each are fine, a note that repeats the card is not.
A folder with a scanner or a parser may carry one note **Known limits**: what the scanner does not handle, in a few lines.

**The table of contents.** One line per card, plus `Errors of this package`; with a *Back to main README* link directly under it:

```markdown
## 🧭 Table of Contents

* [`ensure_dir`](#ensure_dir)
* [`ensure_file`](#ensure_file)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../README.md#-ensure--make-a-state-true)
```

**The link back, twice.** Under the contents, and again at the very end of the file. *Why both:* the reader who has finished a long page should not
have to scroll up to the table of contents just to return to the main README. The anchor is made from the
heading of that domain in the main README, which is why those headings should stay stable ([main guide, rule 4](README_GUIDE_MAIN_README.md#4-the-headings-of-the-sections-are-stable)).
The path follows the depth of the file: `../README.md#…` in the root of `docs/`, `../../README.md#…` one folder down, and one more `../` for every further level (in the library of the guides the root of the helper READMEs is `docs/src/`, so there the path begins with `../../`).

**Errors of this package.** If the folder raises errors of its own: the usual table `Error name | Card | Wraps | Raised by | When`, with
the way the names are formed, if they follow one. If it raises none: one sentence (`It raises no cards of its own: whatever the function raises surfaces unchanged`).

---

## The card

A card describes **one element**: a function, a method, a class, a property, a constant, an action. The card is the basic building block of
both kinds of README (the single-element README is, in a sense, a card that grew into a page).

### The full card

In this order — skip the parts that have nothing to say:

1. **Heading** `` ### `name` `` — the name is the anchor.
2. **One sentence**: what it does and when to reach for it.
3. **Parameters** · 4. **Returns** · 5. **Raises**
6. **Example usage** — `# -> result`, and a refused call as `# -> raises: why`.
7. **Explanation** (optional) — paragraphs that start with a **bold lead**: **Why a strict `bool`.** … A step that gives the same text when it is applied twice may say **Idempotent.** — only where that is true.
8. **Under the hood** — the real code.
9. **💡 note** (optional, one or two per card) — the thing that is easy to get wrong.
10. `[▲ Back to top](#-table-of-contents)`

````markdown
### `ensure_dir`

Guarantees that a directory exists, creating it — and any missing parents — if necessary.

**Parameters:**
* `path` (*PathLike*): The directory path to guarantee.

**Returns:**
* `Path`: The normalized, guaranteed-to-exist directory.

**Raises:**
* `StateError`: Something that is not a directory already occupies the path.

**Example usage:**
```python
ensure_dir("out/reports/2026")      # creates out/, out/reports/ and out/reports/2026/
ensure_dir("notes.txt")             # a file -> raises StateError
```
````

**Parameters.** One bullet per parameter: `name` (*type*, keyword-only, default `…`): what it is. Required first, then the options; a keyword-only parameter says so.
**Readability decides between bullets and a table.** Where some parameter needs a clause of explanation, bullets give it
room; where every parameter is described in one line, or the items are attributes, a table is easier to scan. Common
switches such as `_validate_call` do not tip the choice. One README keeps one way, and finished pages are not converted
for this.

**Raises.** The type and, in brackets, the error name where the library has names; then the exact condition. A card that raises nothing of its own says so.

**Under the hood.** The real code, simplified only by removing noise — **not pseudocode**. The reader who opens the card to learn how a thing is done finds
the answer in the code, and a loose sketch makes them doubt it. Numbered comments (`# 1.`, `# 2.1`) are welcome and match the style of the source.
*Visible by default.* For a card that is a one-liner and repeated many times (thirty actions, a list of presets), and for a block longer than
about fifteen lines, a collapsed form is lighter:

````markdown
<details>
<summary>🔍 Under the hood</summary>

```python
RemoveMatches = create_action(remove_matches, main_param="text", class_name="RemoveMatches")
```

</details>
````

### The variants of the card

The element decides the shape. The variants in use, with a snippet of each in [`CARD_VARIANTS.md.tmpl`](templates/helper_readmes/CARD_VARIANTS.md.tmpl):

| Variant | For | What is different |
|---|---|---|
| **Full** | a function, a method | as above |
| **Constructor** | a class | `` ### `ClassName` ``; the parameters of `__init__`; a *Returns* of the class |
| **Attributes** | a set of read-only or assignable properties | one table `Attribute | Type | Description` instead of Parameters; the errors for the assignable ones |
| **Group** | methods that differ only in a constant (`log_info`, `log_error` …) | one card, a table of the members, one example, one *Under the hood* |
| **Simplified** | a callable that takes no parameters (a preset, a ready-made chain, an alias) | description, `Main input` / `Returns`, an example; no Parameters |
| **Constant** | a value that is not called (a constant, a code, a prefix) | `**Type:**` instead of Parameters; the value; where it is used. An object that is both called and carries attributes may show both lines |
| **Annotation** | a type for signatures | `Definition`, `Accepts`, `Rejects`, an example, **Why …** |
| **Rule** | a thin class over a function (a *Rule*) | Parameters, the example, a note; no *Returns*. The `describe()` text is there when the rule has one; a rule built from other rules has a line `Built from:` instead |
| **Action** | a function wrapped as a pipeline step | `` Wraps `function` ``, *Constructor options*, *Main input* → *Returns*, an example |
| **Table** | a family of fixed definitions (presets, codes, constants, a registry of classes) | no cards: a table per group and a short example; the table *is* the page; at the end a *Quick reference — all N* with the count of each group |
| **Profile** | a ready-made profile of an add-on (a key, what it takes, what its steps do) | a table *at a glance* of all the profiles at the top of the page; for each profile a card in the shape of a *Constant* with a command-line example; profiles that differ in one thing share a table per family; the page ends with *A profile of your own* |

*Why so many:* a card that demands a Parameters list from a constant, or an example from an alias, invents filler. Better to let each element
have the card that fits it, and keep the **order** the same: description, then what goes in and out, then an example, then the code.

Three cases that the table does not name:

* **A preset that is a function.** A preset with a parameter (`html_clean_steps(engine)`) is not an object built once, so the *Simplified* card
  does not fit: it gets the *Full* card and a note **Why a function and not a constant.**
* **A page of one annotation** (`TemplateEngine`) is the *Annotation* card with a table of its values, and nothing more.
* **Many constants** (thirty codes in six groups) use the *Table* variant, not thirty cards.

---

## The README of a single element

For one element that deserves a page of its own ([when](#when-an-element-deserves-its-own-readme)). The pages written so far in this shape
share one backbone, and it is a good one: a **tagline**, the **purpose**, the **principles** behind the design, the **full code**, and a
**before/after** example. What they usually lack is the parameters and errors, which a card would have; the recommendation is to add them.

### The skeleton

| # | Part | | Note |
|---|------|-|------|
| 1 | `` # <emoji> `<lib>/<folder>/<name>` `` | usually | |
| 2 | **Tagline** — one bold line | usually | what it is, in a few words |
| 3 | The **purpose** (1–2 paragraphs) and a short snippet | usually | the problem it solves |
| 4 | **Notes** (`A note on …`) | optional | as in the other kind |
| 5 | `## 🧭 Table of Contents` + link back | usually | |
| 6 | **The element** — description, **Parameters**, **Returns**, **Raises**, an example | usually | the card of the element |
| 7 | **Why it is built this way** — bold-lead principles | usually | 3–6 bullets, each with its reason |
| 8 | **Under the hood** — the complete code | usually | the real code, numbered comments |
| 9 | **Practical usage** — *without* / *with* | usually | the before/after example |
| 10 | **Errors** of the element | usually | a table, or one sentence if none |
| 11 | The link back, again at the end | usually | |

**The before/after example** is a good teacher: the same task done by hand and then with the element, side by side. It shows what the
element saves and lets the reader judge. Mark the two clearly (`Without …` / `With …`) and keep them the same size.

**A data-heavy element** (a validator with eighteen parameters, a tool with several outputs) puts the data in a **table** and the explanation of the
*choices* in a short section after it (why `positive` is sugar for `greater_than=0`, why `is_blank` has three states) — the design notes are
the part a reader cannot get from the table.

**Shared parts.** When several single-element READMEs repeat the same parameters (four options common to every validator), they belong in one
place — a note in the README of the domain, or in an overview — and each page links to it instead of copying.

---

## The overview README

**Optional, and in most libraries not needed.** When the main README has a table of the elements with a link to each helper README, an overview
would only repeat it — and an overview that only lists links is the main README's job.

It earns its place when it has **content of its own**: something true of *all* the elements beneath it that does not belong in the main README
and is not repeated on each element's page. Two cases:

* The main README would otherwise carry **many links to one area** (ten asserts, eight validators) that are not that important in the first overview;
  it links to **one** README instead, and that README holds the links.
* The area has **shared content**: a contract all the elements follow, the common parameters, the layers and how they fit together.

### Skeleton

| Part | Note |
|---|---|
| `` # <emoji> `<lib>/<folder>` `` + tagline | |
| Introduction: what the area is for | |
| **Shared content**: the role of the package, the layers, the common parameters, the contract | the reason the README exists |
| One section per sub-folder: a heading, 2–4 lines, the list of its members, `➡️ [README_…](…)` | |
| The link back, at the end | |

`EXAMPLE_OVERVIEW_EXCEPTION_TESTING.md` is the example: it describes the layers of the testing framework (the shared part) and then each sub-folder
with its list and links.

---

**Elements in the root of the library** (`validate.py`) have no folder: the file is `docs/README_<NAME>.md`, its first line
names the element, and the link back is `../README.md#…`. A sub-sub-folder may be described by the README of its parent
when every element already has a card there.

**A catalogue of many like definitions** (dozens of validated types) can have its tables **generated** from the docstrings,
the signatures and the valid and invalid values of the tests, so that they cannot fall behind.

**A README of a testing tool** shows at least one complete example, a test that runs under pytest, not a fragment with an
undefined `subtests`.

## Pieces every helper README shares

* **`---`** between the major parts, and before each card's `Back to top`: a line is a visual anchor too.
* **`[▲ Back to top](#-table-of-contents)`** at the end of every card; the anchor comes from `## 🧭 Table of Contents`.
* **The link back to the main README**: under the contents and at the end ([above](#section-by-section)).
* **Links between helper READMEs** are **relative** (`README_ANNOTATIONS.md#pattern`, `../README_RULES.md#hassuffix`),
  because the helper READMEs live on GitHub only; links to other libraries are their PyPI address.
* **Headings in a card** are `` ### `name` ``: backticks, no emoji. A heading in words (`### Errors of this package`) is fine for a part that is not an element.
* **Tables** have a header, are aligned if that costs nothing, and say the same thing in every row.
* **💡** is for the one fact that is easy to get wrong; at most one or two per card.
* **Counts are checked** against the code ("thirty actions in six groups").
* **Files:** LF line endings, one newline at the end; prose wrapped at about 100 characters, tables and code not.

---

## Example conventions

The examples of a README are read by a person and can be run by a check, so they are written in one way:

| Case | Written as |
|---|---|
| A result | `# -> value` at the end of the line |
| A refused call | `# -> raises: <why, in a few words>` |
| A step that warns and returns the text as it got it | `# -> 'text'   unchanged, with a UserWarning` |
| A note for the human beside a value | at least **three spaces** after the value, so the check knows where the value ends |
| A long call | the call on as many lines as it needs, the value on the line **below** it: `# -> value` |
| An example that needs another library | the card says which; the import is in the snippet |

```python
remove_blank_lines("a\n\n\nb")                   # -> 'a\nb'
remove_spans("abc", [(2, 1)])                    # -> raises: start is greater than end
step("<broken")                                  # -> '<broken'   unchanged, with a UserWarning
```

*Why:* an example that shows its result in one fixed form can be compared with what the code really returns, and a README that says
something else than the code is found at once. The check runs every example **as written**, so an example must run as it stands.
A `# -> raises:` line only requires that the call raises; the text after it is for the reader. The *Under the hood* blocks are not run;
they are compared with the source instead ([below](#order-of-writing-and-the-checks)).

---

## Order of writing and the checks

**The order.** A README written from the top down has counts and anchors that must be corrected twice; one written from the bottom up
is right the first time, because each page is written once, from what already exists.

| Step | What is done |
|---|---|
| 1 | Read this guide and the templates, then the whole code, with the design notes (`_DESIGN_NOTES`). |
| 2 | Make the map of the documents: one README for each place where [the mirror](#the-mirror-principle) says so. |
| 3 | Write the helper READMEs **from the lowest layer up** — constants, rules, logic, actions, presets, profiles, plugin — because a higher layer links to and counts what lies below it. |
| 4 | Leave the links to other READMEs as placeholders (`@@A:logic@@`) until every README exists, then fill them in with a script. |
| 5 | Write the **main README last**: its tables, counts and links come from what exists. |
| 6 | Run the checks. |

**The checks** — what is compared with what:

| What | Against what |
|---|---|
| Links and anchors, the link back to the main README, *Back to top* | the files and the headings. An anchor keeps the invisible variation selector (U+FE0F) of emoji such as `⚙️`, `⚠️` and `🛠️`, as GitHub does: copy the anchor from the rendered page (`## ⚙️ actions` → `#️-actions`) |
| The table of contents | the cards of the page |
| Every count and every name in the text (*thirty constants*, *eight actions*) | the code |
| The examples | their result: each is run as written and every `# -> value` is compared |
| The *Under the hood* blocks | the sources: every line has to be found there, once the spaces are normalized |
| The About block of the main README | the template |

**What a check of the examples has to know**, so that the script of every author means the same thing:

* A block under a heading *Under the hood*, and a block that follows a line `**Under the hood:**`, is a **copy of the source**: it is compared
  with the source line by line and is **never run** (it holds decorators and imports of its own file).
* A `python` block that contains `def test_` is **a test**, not a snippet: it is a complete file (imports, the class or function under test, the test)
  and is run by **pytest** as a file of its own. The `text` block that follows it (the console output) is **taken from that run** (`pytest -v`,
  without the percent column) and not written by hand, because a hand-written output drifts.
* `# -> value` is compared with the real result, and `# -> raises: …` requires that the statement raises.
* The volatile parts of a README (code copies, results, signatures) are best **generated**: the script cuts a function or a class out of the source
  without its docstring, takes the real signature and the real output of a run, and fails when an example does not pass. The author writes the
  prose and never copies a result by hand. A tool for this is not part of `simplibs-guide` yet.

An example that uses a library which is not installed where the README is written is run **later, with the real library, before
the upload** — a stand-in only proves that the example is written consistently. The links are the first that `simplibs-guide check` follows (the check `link-broken`), and the other
checks are planned. Until they exist, the author of the README does them with a script of their own and
lists the result ([the brief](templates/DOCS_BRIEF.md.tmpl), *What comes back*).

---

## How the text is written

* **The reason comes with the rule.** "Immutable, because a default shared by every call could be changed by accident." A clause is enough.
* **Anchors for the eye:** a bold lead for every principle, a table where there is a comparison, a short paragraph where there is an idea.
  A wall of text is the one thing to avoid; the reader should see the shape of the page before reading it.
* **Present tense, active voice, short sentences.** Plain words; no adjectives that cannot be tested (*robust*, *elegant*, *blazing*).
* **Examples show results**: `# -> value`, and a refused call `# -> raises: <why in a few words>` ([the conventions](#example-conventions)).
* **Code in the card is the real code.** Simplified only by removing noise.
* **Say what is *not* done** when a reader would look for it ("Nothing is created", "not a reservation").

---

## Checklist

- [ ] The file name is `README_<DOMAIN>.md`, without the library, and names the element; the first line names the library and the folder.
- [ ] The README stands where the code stands (the mirror), and every element of the folder has a card, a row, or its own README.
- [ ] The introduction says what the folder is, in one sentence, and shows the import.
- [ ] A "which for what" table, if there are several similar elements.
- [ ] Every note answers one real question and gives its reason.
- [ ] The table of contents lists every card; the link back is under it **and** at the end.
- [ ] Each card has what it needs and no filler; the order is the same everywhere.
- [ ] Parameters are bullets (or a table when many); every error is named with its exact condition.
- [ ] Under the hood is real code; collapsed only for repeated one-liners and for blocks over about fifteen lines.
- [ ] The examples show results and one refused call, written as in [Example conventions](#example-conventions), and they were run.
- [ ] Errors of this package: a table, or one sentence.
- [ ] Every count and every name equals the code; the links resolve.

---

## The examples

Real READMEs, chosen because each shows one part of the guide well. Open the one nearest to the page being written.

| Example | Worth noticing |
|---|---|
| [`EXAMPLE_CARDS_PATH_ENSURE.md`](examples/helper_readmes/EXAMPLE_CARDS_PATH_ENSURE.md) | the classic shape: notes, contents, full cards, a link back twice. Short, so a good first look |
| [`EXAMPLE_CARDS_TEXT_REMOVE.md`](examples/helper_readmes/EXAMPLE_CARDS_TEXT_REMOVE.md) | the **"which for what" table** in the introduction; notes before the contents; full cards with a real *Under the hood* |
| [`EXAMPLE_CARDS_LOGGER_SIMPLELOGGER.md`](examples/helper_readmes/EXAMPLE_CARDS_LOGGER_SIMPLELOGGER.md) | a **class**: constructor card, an *attributes* table, a *group* card for the level methods, the context manager |
| [`EXAMPLE_CARDS_TEXT_PRESETS.md`](examples/helper_readmes/EXAMPLE_CARDS_TEXT_PRESETS.md) | the **simplified card** and the collapsed *Under the hood* |
| [`EXAMPLE_CARDS_TEXT_ACTIONS.md`](examples/helper_readmes/EXAMPLE_CARDS_TEXT_ACTIONS.md) | the **action card** repeated thirty times; a chapter on how an action is built before the cards |
| [`EXAMPLE_CARDS_TEXT_ANNOTATIONS.md`](examples/helper_readmes/EXAMPLE_CARDS_TEXT_ANNOTATIONS.md) | the **annotation card**: *Definition*, *Accepts*, *Rejects*, a **Why …** paragraph |
| [`EXAMPLE_CARDS_PATH_RULES.md`](examples/helper_readmes/EXAMPLE_CARDS_PATH_RULES.md) | the **lighter card** for a family of thin `Rule` classes |
| [`EXAMPLE_TABLES_STYLE_PRESETS.md`](examples/helper_readmes/EXAMPLE_TABLES_STYLE_PRESETS.md) | **tables as the page**: a table per group, a quick reference of all of them at the end |
| [`EXAMPLE_OVERVIEW_EXCEPTION_TESTING.md`](examples/helper_readmes/EXAMPLE_OVERVIEW_EXCEPTION_TESTING.md) | the **overview** README: shared content plus a section per sub-folder |
| [`EXAMPLE_SINGLE_VALIDATE_INT.md`](examples/helper_readmes/EXAMPLE_SINGLE_VALIDATE_INT.md) | a **data-heavy single element**: a table of eighteen parameters, the code it is built on, and notes on the choices |
| [`EXAMPLE_SINGLE_EXCEPTION_RAISE_LOCATION_OFFSET.md`](examples/helper_readmes/EXAMPLE_SINGLE_EXCEPTION_RAISE_LOCATION_OFFSET.md) | the **single-element README as this guide recommends it**: tagline, purpose, parameters and errors, principles, code, before/after. *Written for this guide* from an older page; its examples were not executed |

---

## Open questions

Things seen but **not decided**:

* **A named variant for extension-point READMEs** (how to write your own mode, rule or plugin — `README_CUSTOM_MODES` is one). For now they are written as a README
  with cards that opens with a *how to write your own* chapter ([above](#when-the-folder-is-an-extension-point)); a formal variant waits for a second example.
* **A gallery README** (`README_MODES`: the same data shown in four renderings) is neither shape exactly; whether it needs a name is open.
* **The lighter card for rules** is used in practice but its exact parts (`Parameters`, `describe()`, `Notes`) are not fixed.
* **Whether `protocols/` or a small `tools/` folder get a README** or are covered by their neighbours is a case-by-case choice not yet written down.
* **The collapsed *Under the hood*** is rendered on GitHub; whether anything else reads these files is not checked.
* **A check tool** for the helper READMEs (links back, contents against cards, names against the code) is not written; `simplibs-guide check` covers the links (`link-broken`).
