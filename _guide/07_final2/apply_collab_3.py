#!/usr/bin/env python3
"""apply_collab_3.py: Workflow and the code guide (chapter 13) say the same thing as the new collaboration guide.

Run it AFTER collab_batch_01.txt was turned into files (it adds README_GUIDE_COLLABORATION.md and
the two script templates) and after apply_templates_2.py. Each step is skipped when it is already done.

  1. collaboration/README_GUIDE_WORKFLOW.md (the round 6 version: status "Moved to the structure guides")
     * the status line and the back link point to README_GUIDE_COLLABORATION,
     * the patch script is an apply script: numbered `apply_<topic>_<N>.py`, `--dry-run`, an already
       applied text is skipped, line endings are kept (the section "The change: a patch script" is replaced),
     * `create_files` takes the batch name on the command line and has `--dry-run`,
     * the links to the old `../tests_guides/templates/` files point to the real `.tmpl` files,
     * the back link points to README_GUIDE_COLLABORATION.md (not `_1`),
     * the open questions that are solved by this change (dry-run, the name of the batch, chapter 13.3) are gone.
  2. code/README_GUIDE_CODE.md, chapter 13.3 and 13.5
     * new files come as a numbered batch, changes as an `apply_*.py` script, a whole file again only on purpose.

Rules it keeps:
  * Every text to be replaced must be found exactly once (or be already replaced). Nothing is written
    until every check passes.
  * --dry-run only reports.
  * Line endings are kept: only the bytes of the replaced text change.

Usage (from the root of simplibs-guide, where the docs/ folder is):
    python apply_collab_3.py --dry-run
    python apply_collab_3.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

WF = "docs/collaboration/README_GUIDE_WORKFLOW.md"
CG = "docs/code/README_GUIDE_CODE.md"

# --- exact edits: file -> [(old, new)] ---
EDITS: dict[str, list[tuple[str, str]]] = {
    WF: [
        (
            "Status: \U0001f7e1 **round 6**. Moved to the structure guides because it applies to every file the assistant hands over, "
            "not to tests alone. Written from the way the `logger` tests were delivered and from the batches of this guide.",
            "Status: \U0001f7e1 **round 6**. Moved to the structure guides because it applies to every file the assistant hands over, "
            "not to tests alone. Written from the way the `logger` tests were delivered and from the batches of this guide.\n"
            "The agreement around the mechanics (the start of a thread, one thing at a time, the hand-over) is in "
            "[README_GUIDE_COLLABORATION](README_GUIDE_COLLABORATION.md).",
        ),
        (
            "and **fails loudly** if the old text is not there exactly once.",
            "and **fails loudly** if the old text is not there exactly once (a text that is already changed is reported and skipped).",
        ),
        (
            "The script is [`templates/create_files.template.py`](../tests_guides/templates/create_files.template.py): "
            "the author's script plus two safeguards. It reads the batch file named at its\n"
            "top (`BATCH_FILE`), **checks every path first and writes only then**, and prints `Created` or `Overwritten` for each file, "
            "so an overwrite is visible.",
            "The script is [`create_files.py.tmpl`](../structure/templates/scripts/create_files.py.tmpl): the author's script plus a few safeguards. "
            "It takes the batch file **on the command line** (`BATCH_FILE` at its top is only the default),\n"
            "**checks every path first and writes only then**, and prints `Created` or `Overwritten` for each file, so an overwrite is visible. "
            "`--dry-run` lists what would be created or overwritten and writes nothing. "
            "An empty content makes an empty file (for `py.typed`), and any other content ends with one newline.",
        ),
        (
            "A batch can carry **non-file things too**: a patch script is a file in the batch (`patch_round_4.py`) and the author runs it after creating the files.",
            "A batch can carry **non-file things too**: an apply script is a file in the batch (`apply_tests_4.py`) and the author runs it after creating the files.\n"
            "The names of batches and scripts are agreed in [the agreement](README_GUIDE_COLLABORATION.md#names-that-do-not-repeat).",
        ),
        (
            "2. **The filled-in brief** ([`TESTS_BRIEF.template.md`](../tests_guides/templates/TESTS_BRIEF.template.md)).",
            "2. **The filled-in brief** ([`TESTS_BRIEF.md.tmpl`](../tests/templates/TESTS_BRIEF.md.tmpl)).",
        ),
        (
            "[\u2b05\ufe0f Back to README_GUIDE_COLLABORATION](README_GUIDE_COLLABORATION_1.md)",
            "[\u2b05\ufe0f Back to README_GUIDE_COLLABORATION](README_GUIDE_COLLABORATION.md)",
        ),
        (
            "* **A dry-run switch for `create_files`** (list what would be created and overwritten, write nothing) is not in the template.\n"
            "* **The batch's marker**",
            "* **The batch's marker**",
        ),
        (
            "* **The batch's marker** is a convention of the script; a content that must contain a marker-looking line has no escape yet.\n"
            "* **The name of the batch** is a constant of `create_files` (`BATCH_FILE`); with numbered batches it should be an argument of the command.\n"
            "* **Chapter 13.3 of the code guide** says that a correction is a whole file under the same marker and a small change an `apply_*.py` "
            "script with `--dry-run`; this guide says a patch script, `patch_round_N.py`, and has no `--dry-run`. "
            "This guide decides; chapter 13.3 is to be brought in line.\n",
            "* **The batch's marker** is a convention of the script; a content that must contain a marker-looking line has no escape yet.\n",
        ),
    ],
    CG: [
        (
            "* **Complete files**, each starting with a `# >>> relative/path` line, so that a splitter script can create them.\n"
            "  A correction sends the whole file again under the same marker.\n",
            "* **New files as a numbered batch**, each starting with a `# >>> relative/path` line, so that a splitter script can create them.\n"
            "  A change to an existing file is a small `apply_*.py` script; a whole file is sent again only when most of it changes, and the reply says so\n"
            "  ([the mechanics](../collaboration/README_GUIDE_WORKFLOW.md)).\n",
        ),
        (
            "* **Small edits and documentation** as one `apply_*.py` script: each searched text must match exactly once,\n"
            "  nothing is written unless everything matches, files already changed are skipped, and `--dry-run` shows what\n"
            "  would happen.\n",
            "* **Small edits and documentation** as one `apply_*.py` script: each searched text matches exactly once,\n"
            "  nothing is written unless everything matches, files already changed are skipped, and `--dry-run` shows what\n"
            "  would happen. The template is [`patch.py.tmpl`](../structure/templates/scripts/patch.py.tmpl).\n",
        ),
        (
            "* **One batch at a time**, agreed first, and with a statement whether anything is still needed from the author.\n"
            "  Code, tests and documentation are done in separate threads, and the code thread includes everything of that\n"
            "  version instead of postponing it.\n",
            "* **One batch at a time**, agreed first, and with a statement whether anything is still needed from the author.\n"
            "  Code, tests and documentation are done in separate threads, and the code thread includes everything of that\n"
            "  version instead of postponing it ([the agreement](../collaboration/README_GUIDE_COLLABORATION.md)).\n",
        ),
        (
            "* [ ] The files come whole, with `# >>> path`, with the notes, with a list of changes.",
            "* [ ] New files come in a numbered batch with `# >>> path`, changes as an `apply_*.py` script, with the notes and a list of changes.",
        ),
    ],
}

# --- the section of Workflow that is replaced as a whole: from its heading to the line before "[▲ Back to top]" ---
SECTION_HEADING = "## The change: a patch script\n"
SECTION_END = "\n[▲ Back to top]"
SECTION_NEW = """## The change: a patch script

When a file must change, the reply is **an apply script** (also called a patch script), not a new file. Template: [`patch.py.tmpl`](../structure/templates/scripts/patch.py.tmpl).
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
"""


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=".", help="folder that contains docs/ (default: the current one)")
    ap.add_argument("--dry-run", action="store_true", help="only report, write nothing")
    args = ap.parse_args()

    root = Path(args.root).resolve()
    if not (root / "docs").is_dir():
        print(f"ERROR: there is no docs/ folder in {root}", file=sys.stderr)
        return 2

    problems: list[str] = []
    new_texts: dict[str, str] = {}
    report: list[str] = []

    if not (root / "docs/collaboration/README_GUIDE_COLLABORATION.md").exists():
        problems.append("docs/collaboration/README_GUIDE_COLLABORATION.md is missing: create collab_batch_01.txt first")

    for rel in (WF, CG):
        path = root / rel
        if not path.exists():
            problems.append(f"{rel} does not exist")
            continue
        text = path.read_bytes().decode("utf-8")
        eol = "\r\n" if "\r\n" in text else "\n"
        original = text
        done = skipped = 0

        def fit(s: str) -> str:
            return s.replace("\r\n", "\n").replace("\n", eol)

        for old, new in EDITS[rel]:
            old, new = fit(old), fit(new)
            found = text.count(old)
            if new and new in text and (old in new or found == 0):
                skipped += 1
            elif found == 1:
                text = text.replace(old, new)
                done += 1
            else:
                problems.append(f"{rel}: '{old[:70]}' found {found}x (expected 1)")

        if rel == WF:
            heading, end_mark, body = fit(SECTION_HEADING), fit(SECTION_END), fit(SECTION_NEW)
            if text.count(heading) != 1:
                problems.append(f"{rel}: the heading '{heading.strip()}' found {text.count(heading)}x (expected 1)")
            else:
                start = text.index(heading)
                end = text.find(end_mark, start)
                if end == -1:
                    problems.append(f"{rel}: no '[▲ Back to top]' line after the heading")
                elif text[start:end] == body:
                    skipped += 1
                else:
                    text = text[:start] + body + text[end:]
                    done += 1

        if text != original:
            new_texts[rel] = text
        report.append(f"  * {rel}: {done} done, {skipped} already in place")

    if problems:
        print("Nothing was written. Problems:")
        for x in problems:
            print("  -", x)
        return 1

    print("Changes:" if new_texts else "Nothing to do: everything is already in place.")
    for line in report:
        print(line)

    if args.dry_run:
        print("\n--dry-run: nothing was written.")
        return 0

    for rel, text in new_texts.items():
        (root / rel).write_bytes(text.encode("utf-8"))
    if new_texts:
        print("\nDone.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
