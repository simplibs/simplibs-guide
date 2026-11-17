import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent

# The tests guides, the workflow and the collaboration guide (batch 3). Run from the root of simplibs-guide (the folder with docs/ and src/).
# For every file (relative to this script): a list of (old text, new text). Each old text must occur exactly once.
EDITS: dict[str, list[tuple[str, str]]] = {
    "docs/tests/README_GUIDE_TESTS.md": [
        (
            r"""A second pilot, from the guide alone, is next.""",
            r"""A second pilot, on `simplibs-extractor-html`, was written from the guide alone (1242 tests passed, coverage 100 % after one patch).""",
        ),
        (
            r"""definition folders, summary tests, the public API test, the architecture test""",
            r"""definition folders and their summary checks, the public API test, the architecture test""",
        ),
        (
            r"""how tests and code are handed over and changed: marker batches, `create_files`, patch scripts""",
            r"""how tests and code are handed over and changed: marker batches, `create_files`, apply scripts""",
        ),
        (
            r"""and `patch` in [structure/templates/scripts/](../structure/templates/scripts/)""",
            r"""and `apply` in [structure/templates/scripts/](../structure/templates/scripts/)""",
        ),
        (
            r"""adding `__init__.py` files.
""",
            r"""adding `__init__.py` files.
* **`tests/integration/` is the one folder the mirror does not check** (`UNMIRRORED_FOLDERS` in `test_architecture.py`). It holds what belongs to no
  single file: the summary checks of a definition folder, the argument sweep, a run through several layers.
""",
        ),
        (
            r"""already do it this way, one file per raiser in the mirrored `_validations/` folder.""",
            r"""already do it this way, one file per raiser in the mirrored folder of the raiser (`_validations/`, or `_helpers/` where the raiser is kept there).""",
        ),
        (
            r"""* **Definition-only folders** (a folder of one-line presets) get one summary test per folder, not one file per
  definition (see [section_testing_recipes](sections/section_testing_recipes.md)).""",
            r"""* **Definition-only folders** (a folder of one-line presets) get a test file per definition like every other folder: the mirror has no
  exceptions. The checks that only a whole folder can make are one optional summary test in `tests/integration/`
  (see [section_testing_recipes](sections/section_testing_recipes.md#definition-folders-summary-tests)).""",
        ),
        (
            r"""| C5 | Raisers | One test file per raiser, in the mirrored `_validations/` folder. |""",
            r"""| C5 | Raisers | One test file per raiser, in the mirrored folder of the raiser (`_validations/`, or `_helpers/` where the raiser is kept there). |""",
        ),
        (
            r"""- [ ] The test tree mirrors the code tree; every code file has its test file or is covered by a summary test.""",
            r"""- [ ] The test tree mirrors the code tree; every code file has its test file (the mirror has no exceptions).""",
        ),
        (
            r"""that library should be asked for a public test helper.""",
            r"""the add-ons repeat the same lines, so it is time to ask that library for a public test helper.""",
        ),
    ],
    "docs/tests/sections/section_testing_recipes.md": [
        (
            r"""and from the pilot on `extractor-css`.""",
            r"""and from the pilots on `extractor-css` and `extractor-html`.""",
        ),
        (
            r"""| **Function that warns on damaged input** | plain | The warning for damaged input, no warning for clean input, and the result that still comes back ([Warnings](#warnings)). |""",
            r"""| **Function that warns on damaged input** | plain | The warning for damaged input, no warning for clean input, and the result that still comes back ([Warnings](#warnings)). |
| **Scanner that must not fail** | plain | Hostile and damaged inputs (empty, an unclosed block, only a delimiter) never raise and still give a usable result; a seeded set of samples (block F of the `conftest`) compared with a second way of doing the same. |
| **Step `str → str`** (a text cleaner) | plain; the contract tool of its profile or chain | **Idempotence** where the step is documented so (the result of the step is not changed by a second pass); damaged input returns the original text and one warning; the text between the removed parts is kept byte for byte, line endings included. |
| **Preset builder** (a function that builds a preset from a parameter) | plain | The result equals the preset written by hand for each value of the parameter; an unknown value is refused with its card. |
| **Chain with `>>`** | plain | The chain gives what the steps give one after another in the same order; the order matters, so one case changes when two steps are swapped. |
| **Regex constants** (plain `re` patterns, not terms) | plain | A table of texts the pattern must find and texts it must not, per constant, with the groups that come out; full matching, as for a term. |""",
        ),
        (
            r"""* **When two arguments are wrong, say which is reported first only if the code documents it.** Otherwise a test freezes an implementation detail.""",
            r"""* **When two arguments are wrong, say which is reported first only if the code documents it.** Otherwise a test freezes an implementation detail.
* **A raiser that has no `error_name`** is a gap in the code, not in the test: say so in the observations, and until it is fixed pin the class and the `label`.
* **Do not guess the error of another library.** The class and the `error_name` of a dependency's refusal are taken from its code or its README. Where
  they disagree (the docstring of `register_all` named `StateError`, the README and the run `AlreadyExistsError`), assert what the run shows and say so in the
  observations; where neither names it, assert the general class only.""",
        ),
        (
            r"""A folder in which every file is one line (`RED = StyleDefiner(ANSI.FG_RED)`) would give dozens of files with one or two `assert`s each.
A **summary test per folder** is better: one hand-written table of the folder, and it can check what a test of a single file cannot.

**Use a summary test when** every file is a plain definition with no branches and no more than two behaviors. **Keep one test per file**
when a file has logic.

The file is `tests/<package>/test_<folder>.py` (for example `tests/presets/test_standard_colors.py`); no empty sub-folders are kept for it.""",
            r"""A folder in which every file is one line (`RED = StyleDefiner(ANSI.FG_RED)`) gets **a test file per definition, like every other folder**: the mirror has no
exceptions, and `test_architecture.py` checks it. The test of one definition is short: the value, and what it produces. A pilot with thirty constants and
thirteen profiles went through this way to 100 %.

What a test of one file cannot see is the folder as a whole. Those checks are **one optional summary test** per folder; reach for it when the folder
holds more than a handful of definitions.

The file is `tests/integration/test_<folder>.py` (for example `tests/integration/test_standard_colors.py`). The folder `integration/` is outside the mirror,
so the architecture test does not ask for a source file behind it.""",
        ),
        (
            r"""| **The folder holds exactly the expected files**, and **exports exactly the expected names** | A preset added without a table row, or forgotten in `__init__.py`, fails at once. This replaces the comfort of "every file has its test file". |""",
            r"""| **The folder holds exactly the expected files**, and **exports exactly the expected names** | A preset added without a table row, or forgotten in `__init__.py`, fails at once. |""",
        ),
        (
            r"""has **one table of all of them** and one parametrized test.""",
            r"""has **one table of all of them** and one parametrized test, in `tests/integration/`, because it belongs to no single file.""",
        ),
        (
            r"""summary line and the coverage table are reported back.""",
            r"""summary line and the coverage table are reported back. What a rehearsal in the sandbox may and may not prove is in
[the workflow](../../collaboration/README_GUIDE_WORKFLOW.md#what-can-and-cannot-be-verified-in-the-sandbox).""",
        ),
        (
            r"""The CI matrix of three systems and three Python versions""",
            r"""The CI matrix of three systems and four Python versions""",
        ),
    ],
    "docs/tests/sections/section_testing_tools.md": [
        (
            r"""The tool has no README of its own yet; the call below is the confirmed shape.""",
            r"""Its parameters and the subtests it opens are in [`README_EXTRACTOR_TESTING`](https://github.com/simplibs/simplibs-extractor/blob/main/docs/README_EXTRACTOR_TESTING.md); the call below is the confirmed shape.""",
        ),
        (
            r"""* **`assert_profile`** has no README.
* **A guide for building a new testing tool** (the shared contract above is its beginning) is still missing.""",
            r"""* **A guide for building a new testing tool** (the shared contract above is its beginning) is still missing; every tool of this catalog has a README of its own.""",
        ),
    ],
    "docs/tests/templates/conftest.py.tmpl": [
        (
            r"""    The registries are module-level dictionaries, so whatever one test registers would otherwise stay visible to every later test.""",
            r"""    The registries are module-level dictionaries, so whatever one test registers would otherwise stay visible to every later test.
    Snapshot only what the library itself changes: its own registries and those of another library it registers into (such as the languages of the extractor), no more.""",
        ),
    ],
    "docs/tests/templates/TESTS_BRIEF.md.tmpl": [
        (
            r"""- **Documented surprises to pin down** (behaviors the README says on purpose): *list*""",
            r"""- **Documented surprises to pin down** (behaviors the README says on purpose): *list*
- **Code that must survive damaged input** (a scanner, a parser, a step that warns): *list, or "none"* (the AI then uses block F of the `conftest`, seeded damaged samples)""",
        ),
        (
            r"""1. the batch (and patch scripts) as files,""",
            r"""1. the batch (and apply scripts) as files,""",
        ),
    ],
    "docs/collaboration/README_GUIDE_WORKFLOW.md": [
        (
            r"""* [The change: a patch script](#the-change-a-patch-script)""",
            r"""* [The change: an apply script](#the-change-an-apply-script)""",
        ),
        (
            r"""## The change: a patch script""",
            r"""## The change: an apply script""",
        ),
        (
            r"""When a file must change, the reply is **an apply script** (also called a patch script), not a new file. Template: [`patch.py.tmpl`](../structure/templates/scripts/patch.py.tmpl).""",
            r"""When a file must change, the reply is **an apply script**, not a new file. Template: [`apply.py.tmpl`](../structure/templates/scripts/apply.py.tmpl).""",
        ),
        (
            r"""A library's tests are written from the inside out, so that each batch only uses what an earlier batch already tested:

| Batch | Contents | Why here |
|---|---|---|
| 1 | `conftest.py` (the blocks the library needs), constants, annotations, patterns | nothing depends on anything else |
| 2 | **raisers** (`_validations/`) | every later test that checks a refusal refers to a pinned card |
| 3 | helpers (`_helpers/`) | the small pieces the logic is made of |
| 4 | the logic, class by class, function by function; rules and actions with their tools | the library's behavior |
| 5 | definition folders and their summary tests | they combine the pieces |
| 6 | `test_public_api.py`, `test_architecture.py` | they check the whole, so they come last |
""",
            r"""A library's tests are written from the inside out, **in the order of its layers** (`LAYERS` in `test_architecture.py`), so that each batch only uses what an earlier batch already tested:

| Batch | Contents | Why here |
|---|---|---|
| 1 | `conftest.py` (the blocks the library needs), then the layers that depend on nothing: constants, annotations, patterns | nothing depends on anything else |
| 2… | **one layer after another, in the order of `LAYERS`**; inside a layer the raisers first (in `_validations/` or wherever the raiser is kept), then the helpers, then the logic, class by class, function by function; rules and actions with their tools | a layer uses only layers that are already tested, and every test that checks a refusal refers to a pinned card |
| next | the optional summary tests of the definition folders, in `tests/integration/` | they combine the pieces |
| last | `test_public_api.py`, `test_architecture.py` | they check the whole, so they come last |

A library whose folders are not layers is written in this order: constants, raisers, helpers, the logic, the definition folders, the two last tests.
""",
        ),
        (
            r"""that a test now pins down. These are the most valuable part""",
            r"""that a test now pins down — each marked **pinned** (a test fixes it) or **not pinned** (only noted). These are the most valuable part""",
        ),
        (
            r"""1. **The batch** (and patch scripts, if any) as files.""",
            r"""1. **The batch** (and apply scripts, if any) as files.""",
        ),
        (
            r"""a patch script with the fixes  ◄── summary line + coverage table + failures""",
            r"""an apply script with the fixes  ◄── summary line + coverage table + failures""",
        ),
        (
            r"""* **The answer is a patch**, not a rewritten batch. Coverage gaps get new tests in a new batch; failures get fixes in a patch.""",
            r"""* **The answer is an apply script**, not a rewritten batch. Coverage gaps get new tests in a new batch; failures get fixes in an apply script.
* **A gap is first asked: is the branch reachable?** A branch that no input can reach is dead code — removed from the code, or marked with its reason
  ([C7](../tests/README_GUIDE_TESTS.md#the-conventions)) — and not a missing test.""",
        ),
        (
            r"""| patch scripts apply to the texts they target (a dry run) |""",
            r"""| apply scripts match the texts they target (a dry run) |""",
        ),
        (
            r"""It is a rehearsal, not a proof: the reply says what was measured (for example "line coverage of `logic/`, with shims") and that branch coverage, the real tools and the real libraries were not.""",
            r"""It is a rehearsal, not a proof: the reply says what was measured (for example "line coverage of `logic/`, with shims") and that branch coverage, the real tools and the real libraries were not.

A rehearsal finds the mistakes of the **test** before the author's run: a wrong expected value, a typo, an import that does not exist.

* **A mutation, in the same place.** Break a copy of the code in two or three places (a constant, a branch, the order of two arguments) and run again; a rehearsal in which nothing fails proves nothing.
* **`python -B`**, or `__pycache__` deleted, after every edit of the code in the sandbox: a bytecode file written in the same second can hide the change.
* **The shims are written from the READMEs**, so a failure may be the shim's and not the library's; the reply says which.
* **What it never shows:** the real tools, the real messages, branch coverage, the other systems. It is never reported as "the tests pass".""",
        ),
    ],
    "docs/collaboration/README_GUIDE_COLLABORATION.md": [
        (
            r"""* [Checklist](#checklist)
""",
            r"""* [Long work and breaks](#long-work-and-breaks)
* [Checklist](#checklist)
""",
        ),
        (
            r"""---

## Checklist
""",
            r"""---

## Long work and breaks

* **Before a long reading, one sentence says what is being read and why.** A reader who hears nothing for a while cannot tell work from a stall.
* **A batch is finished in whole before the reply stops.** Half a batch is two things to keep track of; when the budget of the thread ends first,
  the reply says exactly which part is done.
* **After a break (a renewed budget) the work goes on from the last agreed step**, without reading again what is already known, and the first line says where.

[▲ Back to top](#-table-of-contents)

---

## Checklist
""",
        ),
        (
            r"""* [ ] The report says what was seen and what was verified.
""",
            r"""* [ ] The report says what was seen and what was verified.
* [ ] Before a long reading one sentence says what is read; a batch is finished in whole, or the reply says which part is done.
""",
        ),
    ],
    "docs/code/templates/CODE_BRIEF.md.tmpl": [
        (
            r"""1. the batch (and patch scripts) as files,""",
            r"""1. the batch (and apply scripts) as files,""",
        ),
    ],
    "docs/readme/templates/DOCS_BRIEF.md.tmpl": [
        (
            r"""1. the batch (and patch scripts) as files,""",
            r"""1. the batch (and apply scripts) as files,""",
        ),
    ],
    "docs/code/README_GUIDE_CODE.md": [
        (
            r"""The template is [`patch.py.tmpl`](../structure/templates/scripts/patch.py.tmpl).""",
            r"""The template is [`apply.py.tmpl`](../structure/templates/scripts/apply.py.tmpl).""",
        ),
    ],
}

# A template that is renamed: the old name and the new one. Nothing is renamed while anything else is wrong.
RENAMES: dict[str, str] = {
    "docs/structure/templates/scripts/patch.py.tmpl": "docs/structure/templates/scripts/apply.py.tmpl",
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

    renames: list[tuple[Path, Path]] = []
    for old_name, new_name in RENAMES.items():
        old_path, new_path = ROOT / old_name, ROOT / new_name
        if old_path.exists() and not new_path.exists():
            renames.append((old_path, new_path))
            lines.append(f"{old_name}: will be renamed to {Path(new_name).name}")
        elif new_path.exists() and not old_path.exists():
            lines.append(f"{old_name}: already renamed")
        else:
            problems.append(f"{old_name}: cannot be renamed (the old file is missing or the new one exists)")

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
    for old_path, new_path in renames:
        old_path.rename(new_path)
        print(f"Renamed: {old_path.relative_to(ROOT)} -> {new_path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
