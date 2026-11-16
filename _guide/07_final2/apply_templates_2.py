#!/usr/bin/env python3
"""apply_templates_2.py: the templates get their tokens, and the guides get the new names.

Run it AFTER apply_cleanup_1.py. Each step is skipped when it is already done.

  1. tests/templates/test_public_api.py.tmpl and test_architecture.py.tmpl:
     `PACKAGE_NAME = "NAME"` becomes `PACKAGE_NAME = "@@IMPORT@@"`, and a
     `TODO(simplibs)` stands where the author writes (the public names, the sub-packages, the layers).
  2. structure/MANIFEST.toml: test_public_api is no longer pending (it is `fill`: it has a TODO);
     test_architecture is added (`fill`); conftest is added as `pending` (optional, still to be adapted).
  3. The guides: every `.template` ending and every link to the old `_old/templates2/` folder
     becomes the real `.tmpl` file (README_GUIDE_STRUCTURE, README_GUIDE_CODE, README_GUIDE_MAIN_README,
     README_GUIDE_TESTS, section_testing_setup, section_testing_recipes, README_GUIDE_WORKFLOW).
     The same goes for the names of the helper README templates (the guide, the example and the
     comments inside the templates), and for the two rows that pointed at the whole old folder.

Rules it keeps:
  * Each text to be replaced must be found exactly as many times as expected. Nothing is written
    until every check passes.
  * --dry-run only reports.
  * Line endings are kept: only the bytes of the replaced text change.

Usage (from the root of simplibs-guide, where the docs/ folder is):
    python apply_templates_2.py --dry-run
    python apply_templates_2.py
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from pathlib import Path

# ---------------------------------------------------------------------------
# exact edits: file -> [(old, new, expected count of old)]
# ---------------------------------------------------------------------------
EXACT: dict[str, list[tuple[str, str, int]]] = {}


def add(path: str, old: str, new: str, count: int = 1) -> None:
    EXACT.setdefault(path, []).append((old, new, count))


# --- 1. the test templates ---
TPA = "docs/tests/templates/test_public_api.py.tmpl"
add(TPA,
    'PACKAGE_NAME = "NAME"  # <- the only line to change: the part after `simplibs.`',
    'PACKAGE_NAME = "@@IMPORT@@"  # the part after `simplibs.`, filled in by the generator')
add(TPA,
    "# The public names, written out by hand and grouped by what they are. Adding or removing one is a decision.",
    "# TODO(simplibs): The public names, written out by hand and grouped by what they are. Adding or removing one is a decision.")
add(TPA,
    "# The sub-packages of the root: besides the public names the package shows only these.",
    "# TODO(simplibs): The sub-packages of the root: besides the public names the package shows only these.")

TAR = "docs/tests/templates/test_architecture.py.tmpl"
add(TAR,
    'PACKAGE_NAME = "NAME"  # <- the part after `simplibs.`',
    'PACKAGE_NAME = "@@IMPORT@@"  # the part after `simplibs.`, filled in by the generator')
add(TAR,
    "# Every layer looks only at the layers before it (to the left). Leave the list empty where the folders are not layers:",
    "# TODO(simplibs): Every layer looks only at the layers before it (to the left). Leave the list empty where the folders are not layers:")

# --- 2. MANIFEST ---
MF = "docs/structure/MANIFEST.toml"
add(MF,
    "# status: pending = the template still has to be adapted (renamed, tokens added); the generator skips it",
    "# status: pending = the template still has to be adapted (tokens added, TODO(simplibs) put where the author writes); the generator skips it")
MF_OLD_TAIL = (
    'kind = "tokens"\n'
    'status = "pending"                                # the line `PACKAGE_NAME = "NAME"` becomes '
    '`PACKAGE_NAME = "@@IMPORT@@"`, and the file is renamed to test_public_api.py.template'
)
MF_NEW_TAIL = (
    'kind = "fill"\n'
    "\n"
    "[[template]]\n"
    'source = "tests/templates/test_architecture.py.tmpl"\n'
    'target = "tests/test_architecture.py"\n'
    'kind = "fill"\n'
    "\n"
    "[[template]]\n"
    'source = "tests/templates/conftest.py.tmpl"\n'
    'target = "tests/conftest.py"\n'
    'kind = "fill"\n'
    'status = "pending"                                # optional, only for a library that needs shared fixtures; '
    "its `# <- ...` places and the plain NAME still have to become TODO(simplibs) and a token"
)
add(MF, MF_OLD_TAIL, MF_NEW_TAIL)

# --- 3. README_GUIDE_STRUCTURE ---
ST = "docs/structure/README_GUIDE_STRUCTURE.md"
add(ST, "and `.template` at the end** (`pyproject.toml.template`)", "and `.tmpl` at the end** (`pyproject.toml.tmpl`)")
add(ST, "With `.template` last they leave it alone", "With `.tmpl` last they leave it alone")
add(ST, "and cut `.template` off the name.", "and cut `.tmpl` off the name.")
for name in (".gitignore", ".gitattributes", "LICENSE", "tests.yml", "pyproject.toml", "CHANGELOG.md"):
    add(ST, f"[`{name}.template`](templates/{name}.tmpl)", f"[`{name}.tmpl`](templates/{name}.tmpl)")
add(ST,
    "[`README_MAIN.md.template`](../readme/templates/main_readmes/README_MAIN.md.template)",
    "[`README_MAIN.md.tmpl`](../readme/templates/main_readmes/README_MAIN.md.tmpl)")
add(ST,
    "[`__init__.py.template`](templates/__init__.py.template)",
    "[`__init__.py.tmpl`](templates/__init__.py.tmpl)")
add(ST,
    "[`test_public_api.template.py`](../tests_guides/templates/test_public_api.template.py), "
    'still to be renamed ([MANIFEST](MANIFEST.toml), `status = "pending"`)',
    "[`test_public_api.py.tmpl`](../tests/templates/test_public_api.py.tmpl)")

# --- 4. the code guide: the table of templates (the width of the column is kept) ---
CG = "docs/code/README_GUIDE_CODE.md"
for name in ("logic_function", "class", "rule", "raiser", "definition", "init"):
    add(CG, f"`{name}.template.py`", f"`{name}.py.tmpl`    ")

# --- 5. the main README guide ---
add("docs/readme/README_GUIDE_MAIN_README.md",
    "[`README_MAIN.template.md`](templates/main_readmes/README_MAIN.md.tmpl)",
    "[`README_MAIN.md.tmpl`](templates/main_readmes/README_MAIN.md.tmpl)")

# --- 6. the tests setup: the sentence about the one line to change ---
add("docs/tests/sections/section_testing_setup.md",
    "the one line to change is `PACKAGE_NAME`, then `EXPECTED` is filled in.",
    "the generator fills in `PACKAGE_NAME`, and `EXPECTED` is written by hand.")
add("docs/tests/sections/section_testing_setup.md",
    "each part has a template in [`templates/`](../../_old/templates2/).",
    "each part has a template, linked in the table below.")

# --- 7. the tests guide: the row of the templates folder (the templates now live in two places) ---
add("docs/tests/README_GUIDE_TESTS.md",
    "| [templates/](../../_old/templates2/) | `tests.yml`, the `pyproject` test block, `conftest` (a menu of blocks), "
    "`test_public_api`, `test_architecture`, `create_files`, `patch` | ✅ |",
    "| [templates/](templates/) | `conftest` (a menu of blocks), `test_public_api`, `test_architecture`; "
    "`tests.yml` and the `pyproject` test block are in [structure/templates/](../structure/templates/), "
    "`create_files` and `patch` in its [scripts/](../structure/templates/scripts/) | ✅ |")

# --- 8. the helper READMEs: the names of the templates (guide, example, and the comments in the templates) ---
HG = "docs/readme/README_GUIDE_HELPER_READMES.md"
add(HG, "README_HELPER_CARDS.template.md", "README_HELPER_CARDS.md.tmpl", 1)
add(HG, "CARD_VARIANTS.template.md", "CARD_VARIANTS.md.tmpl", 2)
add(HG, "README_HELPER_SINGLE.template.md", "README_HELPER_SINGLE.md.tmpl", 1)
add("docs/readme/examples/helper_readmes/EXAMPLE_SINGLE_EXCEPTION_RAISE_LOCATION_OFFSET.md",
    "README_HELPER_SINGLE.template.md", "README_HELPER_SINGLE.md.tmpl", 1)
add("docs/readme/templates/helper_readmes/CARD_VARIANTS.md.tmpl",
    "README_HELPER_CARDS.template.md", "README_HELPER_CARDS.md.tmpl", 2)
add("docs/readme/templates/helper_readmes/README_HELPER_CARDS.md.tmpl",
    "CARD_VARIANTS.template.md", "CARD_VARIANTS.md.tmpl", 2)

# ---------------------------------------------------------------------------
# links to the old _old/templates2/ folder: file -> expected number of links
# ---------------------------------------------------------------------------
LINK_FILES = {
    "docs/tests/sections/section_testing_setup.md": 10,
    "docs/tests/sections/section_testing_recipes.md": 3,
    "docs/tests/README_GUIDE_TESTS.md": 5,
    "docs/collaboration/README_GUIDE_WORKFLOW.md": 3,
}
# the old file name -> (the new name, the new path from docs/)
OLD_TO_NEW = {
    "test_public_api.template.py":   ("test_public_api.py.tmpl",   "docs/tests/templates/test_public_api.py.tmpl"),
    "test_architecture.template.py": ("test_architecture.py.tmpl", "docs/tests/templates/test_architecture.py.tmpl"),
    "conftest.template.py":          ("conftest.py.tmpl",          "docs/tests/templates/conftest.py.tmpl"),
    "TESTS_BRIEF.template.md":       ("TESTS_BRIEF.md.tmpl",       "docs/tests/templates/TESTS_BRIEF.md.tmpl"),
    "tests.yml.template":            ("tests.yml.tmpl",            "docs/structure/templates/tests.yml.tmpl"),
    "pyproject_tests.template.toml": ("pyproject.toml.tmpl",       "docs/structure/templates/pyproject.toml.tmpl"),
    "create_files.template.py":      ("create_files.py.tmpl",      "docs/structure/templates/scripts/create_files.py.tmpl"),
    "patch.template.py":             ("patch.py.tmpl",             "docs/structure/templates/scripts/patch.py.tmpl"),
}
LINK_RE = re.compile(r"\[([^\]\n]*)\]\((\.\./\.\./_old/templates2/([^)\s]+))\)")


def rewrite_links(text: str, file_rel: str, root: Path, problems: list[str]) -> tuple[str, int]:
    """Rewrite every link to _old/templates2/ in `text`; return the new text and the number of links."""
    file_dir = (root / file_rel).parent
    count = 0

    def repl(m: re.Match) -> str:
        nonlocal count
        label, _, old_name = m.group(1), m.group(2), m.group(3)
        if old_name not in OLD_TO_NEW:
            problems.append(f"{file_rel}: the link to _old/templates2/{old_name} is not in the table of this script")
            return m.group(0)
        new_name, new_from_docs = OLD_TO_NEW[old_name]
        target = root / new_from_docs
        if not target.exists():
            problems.append(f"{file_rel}: the new target {new_from_docs} does not exist")
            return m.group(0)
        rel = os.path.relpath(target, file_dir).replace(os.sep, "/")
        bare = label.strip("`")
        ticks = "`" if label.startswith("`") else ""
        if bare == old_name:
            new_label = f"{ticks}{new_name}{ticks}"
        elif bare == f"templates/{old_name}":
            # a label with a folder in front: keep the folder only where it really is the folder of the target
            new_label = f"{ticks}{rel if rel.startswith('templates/') else new_name}{ticks}"
        else:
            new_label = label            # "template", "the template": the words stay
        count += 1
        return f"[{new_label}]({rel})"

    return LINK_RE.sub(repl, text), count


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
    new_texts: dict[str, str] = {}      # file -> the text to write
    report: list[str] = []

    files = sorted(set(EXACT) | set(LINK_FILES))
    for rel in files:
        path = root / rel
        if not path.exists():
            problems.append(f"{rel} does not exist")
            continue
        text = path.read_bytes().decode("utf-8")
        original = text
        done = []

        # exact edits
        for old, new, expected in EXACT.get(rel, []):
            n_old = text.count(old)
            if n_old == expected:
                text = text.replace(old, new)
                done.append(f"{expected}x: {old[:60]!r}")
            elif n_old == 0 and text.count(new) >= 1:
                pass                                    # already done
            else:
                problems.append(f"{rel}: '{old[:70]}' found {n_old}x (expected {expected})")

        # links to _old/templates2/
        if rel in LINK_FILES:
            before = len(LINK_RE.findall(text))
            if before:
                if before != LINK_FILES[rel]:
                    problems.append(f"{rel}: {before} links to _old/templates2/ (expected {LINK_FILES[rel]})")
                else:
                    text, n = rewrite_links(text, rel, root, problems)
                    done.append(f"{n} link(s) to _old/templates2/ rewritten")

        if text != original:
            new_texts[rel] = text
            report.append(f"  * {rel}: " + "; ".join(done) if len(done) < 4 else f"  * {rel}: {len(done)} edits")

    if problems:
        print("Nothing was written. Problems:")
        for x in problems:
            print("  -", x)
        return 1

    if not new_texts:
        print("Nothing to do: everything is already in place.")
        return 0

    print("Planned changes:")
    for line in report:
        print(line)

    if args.dry_run:
        print("\n--dry-run: nothing was written.")
        return 0

    for rel, text in new_texts.items():
        (root / rel).write_bytes(text.encode("utf-8"))

    # what is left of the old ways, for the author's eyes (it does not stop anything)
    left = []
    for p in sorted((root / "docs").rglob("*")):
        if p.is_file() and p.suffix in {".md", ".toml", ".tmpl"}:
            t = p.read_text(encoding="utf-8")
            for i, line in enumerate(t.splitlines(), 1):
                if "_old/" in line or re.search(r"\.template\b", line):
                    left.append(f"{p.relative_to(root).as_posix()}:{i}")
    print("\nDone.")
    if left:
        print(f"Still mentioning `_old/` or `.template` ({len(left)}), for a later step:")
        for x in left[:30]:
            print("  ", x)
    return 0


if __name__ == "__main__":
    sys.exit(main())
