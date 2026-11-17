import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent

# Cards and texts of the README guides (batch 2). Run from the root of simplibs-guide (the folder with docs/ and src/).
# For every file (relative to this script): a list of (old text, new text). Each old text must occur exactly once.
EDITS: dict[str, list[tuple[str, str]]] = {
    "docs/readme/README_GUIDE_HELPER_READMES.md": [
        (
            r"""* [How the text is written](#how-the-text-is-written)
""",
            r"""* [Example conventions](#example-conventions)
* [Order of writing and the checks](#order-of-writing-and-the-checks)
* [How the text is written](#how-the-text-is-written)
""",
        ),
        (
            r"""(`logger`: `handlers/`, `levels/`, `formatting/` …) keeps every README in the root of `docs/`.""",
            r"""(`logger`: `handlers/`, `levels/`, `formatting/` …) keeps every README in the root of `docs/`.

*A sub-folder of a domain* (`logic/templates/` beside the other folders of `logic/`) is the first situation of the table below: it has
its own README, `README_<LIB>_TEMPLATES.md`, and the README stands in the folder of its parent (`docs/logic/`), not in a folder of its
own. The main README gives the sub-folder a section of its own, `` ## 🧾 `logic/templates/` — … ``, after the section of its parent.""",
        ),
        (
            r"""Add one only when there is a real reason; five notes of one sentence each are fine, a note that repeats the card is not.""",
            r"""Add one only when there is a real reason; five notes of one sentence each are fine, a note that repeats the card is not.
A folder with a scanner or a parser may carry one note **Known limits**: what the scanner does not handle, in a few lines.""",
        ),
        (
            r"""7. **Explanation** (optional) — paragraphs that start with a **bold lead**: **Why a strict `bool`.** …""",
            r"""7. **Explanation** (optional) — paragraphs that start with a **bold lead**: **Why a strict `bool`.** … A step that gives the same text when it is applied twice may say **Idempotent.** — only where that is true.""",
        ),
        (
            r"""*Visible by default.* For a card that is a one-liner and repeated many times (thirty actions, a list of presets) a collapsed form is lighter:""",
            r"""*Visible by default.* For a card that is a one-liner and repeated many times (thirty actions, a list of presets), and for a block longer than
about fifteen lines, a collapsed form is lighter:""",
        ),
        (
            r"""| **Rule** | a thin class over a function (a *Rule*) | Parameters, the `describe()` text, the example, a note; no *Returns* |""",
            r"""| **Rule** | a thin class over a function (a *Rule*) | Parameters, the example, a note; no *Returns*. The `describe()` text is there when the rule has one; a rule built from other rules has a line `Built from:` instead |""",
        ),
        (
            r"""| **Action** | a function wrapped as a pipeline step | `` Wraps `function` ``, *Constructor options*, *Main input* → *Returns*, an example |""",
            r"""| **Action** | a function wrapped as a pipeline step | `` Wraps `function` ``, *Constructor options*, *Main input* → *Returns*, an example |
| **Profile** | a ready-made profile of an add-on (a key, what it takes, what its steps do) | a table *at a glance* of all the profiles at the top of the page; for each profile a card in the shape of a *Constant* with a command-line example; profiles that differ in one thing share a table per family; the page ends with *A profile of your own* |""",
        ),
        (
            r"""| **Table** | a family of fixed definitions (presets, codes, a registry of classes) | no cards: a table per group and a short example; the table *is* the page |""",
            r"""| **Table** | a family of fixed definitions (presets, codes, constants, a registry of classes) | no cards: a table per group and a short example; the table *is* the page; at the end a *Quick reference — all N* with the count of each group |""",
        ),
        (
            r"""have the card that fits it, and keep the **order** the same: description, then what goes in and out, then an example, then the code.""",
            r"""have the card that fits it, and keep the **order** the same: description, then what goes in and out, then an example, then the code.

Three cases that the table does not name:

* **A preset that is a function.** A preset with a parameter (`html_clean_steps(engine)`) is not an object built once, so the *Simplified* card
  does not fit: it gets the *Full* card and a note **Why a function and not a constant.**
* **A page of one annotation** (`TemplateEngine`) is the *Annotation* card with a table of its values, and nothing more.
* **Many constants** (thirty codes in six groups) use the *Table* variant, not thirty cards.""",
        ),
        (
            r"""## How the text is written

* **The reason comes with the rule.**""",
            r"""## Example conventions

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
| Links and anchors, the link back to the main README, *Back to top* | the files and the headings. An anchor is made without the variation selector of an emoji (`⚙️ actions` → `#-actions--pipeline-steps`) |
| The table of contents | the cards of the page |
| Every count and every name in the text (*thirty constants*, *eight actions*) | the code |
| The examples | their result: each is run as written and every `# -> value` is compared |
| The *Under the hood* blocks | the sources: every line has to be found there, once the spaces are normalized |
| The About block of the main README | the template |

An example that uses a library which is not installed where the README is written is run **later, with the real library, before
the upload** — a stand-in only proves that the example is written consistently. `check_docs.py` covers the links; the other
checks are planned as checks of `simplibs-guide`. Until they exist, the author of the README does them with a script of their own and
lists the result ([the brief](templates/DOCS_BRIEF.md.tmpl), *What comes back*).

---

## How the text is written

* **The reason comes with the rule.**""",
        ),
        (
            r"""* **Examples show results**: `# -> value`, and a refused call `# -> raises: <why in a few words>`.""",
            r"""* **Examples show results**: `# -> value`, and a refused call `# -> raises: <why in a few words>` ([the conventions](#example-conventions)).""",
        ),
        (
            r"""- [ ] Under the hood is real code; collapsed only for repeated one-liners.""",
            r"""- [ ] Under the hood is real code; collapsed only for repeated one-liners and for blocks over about fifteen lines.""",
        ),
        (
            r"""- [ ] The examples show results and one refused call.""",
            r"""- [ ] The examples show results and one refused call, written as in [Example conventions](#example-conventions), and they were run.""",
        ),
    ],
    "docs/readme/README_GUIDE_MAIN_README.md": [
        (
            r"""Every rule below has a reason. When a case is not covered, decide by the reason, not by the nearest example.""",
            r"""Every rule below has a reason. When a case is not covered, decide by the reason, not by the nearest example.

**Write the main README last**, after the helper READMEs ([the order of writing](README_GUIDE_HELPER_READMES.md#order-of-writing-and-the-checks)):
its tables, counts and links come from what already exists.""",
        ),
        (
            r"""results are written as `# -> value`. It should run as it stands.""",
            r"""results are written as `# -> value` ([the conventions](README_GUIDE_HELPER_READMES.md#example-conventions)). It should run as it stands.
A library with a command line may open with a `bash` block followed by a `python` block; each runs as it stands.""",
        ),
        (
            r"""Optional, after the table: *what is an exception and what is not*""",
            r"""**Shape C — the library has no exceptions of its own** (it passes on what the libraries below it raise, as `simplibs-extractor-css` does).
The paragraph says so in one sentence, and the table is the second one, `Situation | How it is reported`: a refused parameter → the
card of the library below, a file that cannot be processed → a warning (`UserWarning`) and the text unchanged, and so on.
**A warning is not an exception**: it belongs in this table and not in a list of errors. A library with a single card of its own
(`ParamError` in `simplibs-extractor-html`) uses Shape A with one row and the second table beside it; Shape A may carry a column
`Raised by` when the reader must know which function raises.

Optional, after the table: *what is an exception and what is not*""",
        ),
        (
            r"""* The link appears **once**, below the table.
""",
            r"""* The link appears **once**, below the table.
* A **large family** (about fifteen names or more: thirty constants, thirteen profiles) is shown as its **groups with their counts**
  (*thirty constants in six groups*) and the complete table stays in the helper README. The main README is a map; it is not
  made longer by a list that the helper README already has in full.
""",
        ),
        (
            r"""---

## Optional sections
""",
            r"""**A sub-folder of a domain** (`logic/templates/`) gets a section of its own after the section of its parent, with the heading
`` ## 🧾 `logic/templates/` — … ``; its helper README stands in the folder of the parent
([where things live](README_GUIDE_HELPER_READMES.md#the-mirror-principle)).

---

## Optional sections
""",
        ),
        (
            r"""| **An add-on** to another library | the relation note says whose add-on it is and how it is found; a `🔌 plugin/` section; `📚 Documentation` | extractor-python, extractor-javascript |
""",
            r"""| **An add-on** to another library | the relation note says whose add-on it is and how it is found; a `🔌 plugin/` section; `📚 Documentation` | extractor-python, extractor-javascript |

**An add-on built on other add-ons** (`simplibs-extractor-html` stands on the JavaScript and the CSS add-on): *Installation* lists them,
*Related libraries* says what each does here, and the section of the presets has a short note *A note on the other add-ons*.

**An add-on with profiles** ends the section of its profiles with *A profile of your own*: the few lines of `register_all` and of the
entry point, and two links — [`README_EXTRACTOR_PLUGINS`](https://github.com/simplibs/simplibs-extractor/blob/main/docs/README_EXTRACTOR_PLUGINS.md) (how an add-on is found and how profiles are named) and
[`README_EXTRACTOR_TESTING`](https://github.com/simplibs/simplibs-extractor/blob/main/docs/README_EXTRACTOR_TESTING.md) (`assert_profile`, which tests a profile in one call). Every profile of the add-on is tested with it.
""",
        ),
        (
            r"""* **The length.** The newest READMEs are 20–27 KB, the extractor 38 KB. Whether a main README over a
  limit must move material into the helpers is not decided.""",
            r"""* **The length.** The newest READMEs are 20–27 KB, the extractor 38 KB. There is no hard limit; the soft rule is the one under
  Shape 1 (a large family is shown as groups with counts, the full table is in the helper README). Whether a fixed limit is needed
  is not decided.""",
        ),
    ],
    "docs/readme/templates/helper_readmes/CARD_VARIANTS.md.tmpl": [
        (
            r"""| 10 | [Table](#10-table) | a family of fixed definitions |
""",
            r"""| 10 | [Table](#10-table) | a family of fixed definitions |
| 11 | [Profile](#11-profile) | a ready-made profile of an add-on |
""",
        ),
        (
            r"""For a callable that takes no parameters (a preset, a chain, an alias): no *Parameters*. A value that is not called is variant 6.""",
            r"""For a callable that takes no parameters (a preset, a chain, an alias): no *Parameters*. A value that is not called is variant 6.
A preset that **is a function** with a parameter (`html_clean_steps(engine)`) takes the Full card instead, with a note **Why a function and not a constant.**""",
        ),
        (
            r"""## 7. Annotation

````markdown""",
            r"""## 7. Annotation

A page of **one** annotation is this card and nothing more; when the type has two or more values, add a table of them.

````markdown""",
        ),
        (
            r"""A lighter card for a family of thin classes. No *Returns*; the failure text is the `describe()`.""",
            r"""A lighter card for a family of thin classes. No *Returns*. The failure text is the `describe()` when the rule has one; a rule built from
other rules has a line `Built from:` instead.""",
        ),
        (
            r"""**`describe()`:** `"<the description>"` · `"<the description with an option>"`.
""",
            r"""**`describe()`:** `"<the description>"` · `"<the description with an option>"`.
<!-- a rule built from other rules has no text of its own:  **Built from:** `<RuleA>` and `<RuleB>`. -->
""",
        ),
        (
            r"""The table is the page: one per group, with a short example. For presets, codes, or a registry of classes.""",
            r"""The table is the page: one per group, with a short example. For presets, codes, **constants** (thirty of them, in groups), or a registry of classes.""",
        ),
        (
            r"""*At the end of a page of tables, a "Quick reference — all <N>" table (group, count, members) gives the whole at a glance.*
""",
            r"""*At the end of a page of tables, a "Quick reference — all <N>" table (group, count, members) gives the whole at a glance.*

---

## 11. Profile

For the profiles of an add-on (`python/code-clean`). The page opens with the table of all of them; each profile then has a card in the shape of
the *Constant* (variant 6) with a command-line example. Profiles that differ in one thing (the same output for several engines) share **one table
per family** instead of a card each. The page ends with *A profile of your own*.

````markdown
### The profiles at a glance

| Key                | Output           | Takes (`include`) | Leaves out (`exclude`) | Steps                          |
|--------------------|------------------|-------------------|------------------------|--------------------------------|
| `<system>/<name>`  | `<output_name>`  | <rule>            | <rule>                 | <what is done, per suffix>     |

### `<system>/<name>`

<What the profile gathers, in one sentence, and when to choose it.>

**Type:**
* `Profile`: key `<system>/<name>`, output `<output_name>`

**Example usage:**
```bash
simplibs-extractor <system> <name> <source>      # -> <source>/<output_name>
```
```python
extract(source="<source>", profile="<system>/<name>")
```

> 💡 <The one fact that is easy to get wrong about the profile.>

[▲ Back to top](#-table-of-contents)

### A profile of your own

<Two sentences: a profile is one `register_profile(...)` call in `register_all`, registered with `replace_existing=True`.>

```python
<the few lines of register_all>
```

<Two sentences: the entry point in `pyproject.toml`, and that every profile is tested with `assert_profile`;
links to the plugins README and to the testing README of the parent library.>

[▲ Back to top](#-table-of-contents)
````
""",
        ),
    ],
    "docs/readme/templates/DOCS_BRIEF.md.tmpl": [
        (
            r"""3. the result of the check of all the files (links and anchors, the same fact in several places, leftovers such as `TODO(simplibs)`),""",
            r"""3. the result of the check of all the files (links and anchors, the same fact in several places, the counts against the code, the examples run, the *Under the hood* blocks found in the sources, leftovers such as `TODO(simplibs)`),""",
        ),
        (
            r"""5. what could not be verified in the sandbox (the upload happens on the author's machine),""",
            r"""5. what could not be verified in the sandbox (the upload happens on the author's machine; so are the examples that need libraries not installed here — they are run there, with the real libraries, before the upload),""",
        ),
    ],
    "docs/README_GUIDE.md": [
        (
            r"""* **The tools** (`check_docs.py` for the links and anchors, a generator of a new library from `MANIFEST.toml`) are planned in `src/simplibs/guide/`; none exists yet.""",
            r"""* **The tools** (`check_docs.py` for the links and anchors, a generator of a new library from `MANIFEST.toml`) are planned in `src/simplibs/guide/`; none exists yet. The checks of the READMEs that go beyond the links (counts, examples, the *Under the hood* blocks) are described in [the helper guide](readme/README_GUIDE_HELPER_READMES.md#order-of-writing-and-the-checks) and are planned as checks of `simplibs-guide`.""",
        ),
    ],
}

# For every file, optionally: sections to replace as a whole, (heading line, new section text).
# A section runs from its heading to the next line that is exactly `---`.
SECTIONS: dict[str, list[tuple[str, str]]] = {}


def fit(text: str, eol: str) -> str:
    """Write a text with the line endings of the file it is searched in."""
    return text.replace("\r\n", "\n").replace("\n", eol)


def edit(text: str, old: str, new: str, where: str, problems: list[str]) -> tuple[str, str]:
    """Return the new text and a status: 'done', 'skipped' (already applied) or 'failed' (the miss goes to `problems`)."""
    found = text.count(old)

    if new and new in text:
        if old in new or found == 0:
            return text, "skipped"
        problems.append(f"{where}: both the old and the new text are in the file: {old[:60]!r}")
        return text, "failed"

    if found == 1:
        return text.replace(old, new), "done"

    problems.append(f"{where}: expected the old text exactly once, found {found}x: {old[:60]!r}")
    return text, "failed"


def replace_section(text: str, heading: str, new_body: str, eol: str, where: str, problems: list[str]) -> tuple[str, str]:
    if text.count(heading) != 1:
        problems.append(f"{where}: expected exactly one heading {heading[:60]!r}, found {text.count(heading)}")
        return text, "failed"
    start = text.index(heading)
    end = text.find(f"{eol}---{eol}", start)
    if end == -1:
        problems.append(f"{where}: no `---` line after {heading[:60]!r}")
        return text, "failed"
    if text[start:end] == new_body:
        return text, "skipped"
    return text[:start] + new_body + text[end:], "done"


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply the edits listed at the top of this script.")
    parser.add_argument("--dry-run", action="store_true", help="report what would happen, write nothing")
    arguments = parser.parse_args()

    problems: list[str] = []
    results: dict[Path, str] = {}
    lines: list[str] = []

    for name in [*EDITS, *(name for name in SECTIONS if name not in EDITS)]:
        path = ROOT / name
        if not path.exists():
            problems.append(f"{name}: the file does not exist")
            continue

        original = path.read_bytes().decode("utf-8")
        eol = "\r\n" if "\r\n" in original else "\n"
        text, counts = original, {"done": 0, "skipped": 0, "failed": 0}

        for old, new in EDITS.get(name, []):
            text, status = edit(text, fit(old, eol), fit(new, eol), name, problems)
            counts[status] += 1
        for heading, body in SECTIONS.get(name, []):
            text, status = replace_section(text, fit(heading, eol), fit(body, eol), eol, name, problems)
            counts[status] += 1

        lines.append(f"{name}: {counts['done']} done, {counts['skipped']} already applied")
        if text != original:
            results[path] = text

    # Nothing is written while anything is wrong.
    if problems:
        print("Nothing was written. Problems:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print("\n".join(lines))
    if arguments.dry_run:
        print("\nDry run, nothing written.")
        return 0

    for path, text in results.items():
        path.write_bytes(text.encode("utf-8"))
        print(f"Patched: {path.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
