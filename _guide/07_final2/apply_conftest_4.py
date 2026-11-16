#!/usr/bin/env python3
"""apply_conftest_4.py: conftest.py.tmpl is a menu, so it leaves the MANIFEST and gets its TODO(simplibs).

Run it AFTER apply_templates_2.py. Each step is skipped when it is already done.

  1. tests/templates/conftest.py.tmpl: the four places written as `# <- ...` (the library whose switch is isolated,
     the registries, the environment variables, the base class) and the header become `TODO(simplibs)`, so one search
     finds everything a copy of the menu still has to decide.
  2. structure/MANIFEST.toml: the `conftest` entry (added as pending by apply_templates_2.py) is removed,
     because the template is a menu of blocks to copy from, not a file every library has, and a note says so.
     The legend of `status: pending` goes too: nothing uses it any more.

Rules it keeps:
  * Every text to be replaced must be found exactly once (or be already replaced). Nothing is written
    until every check passes.
  * --dry-run only reports.
  * Line endings are kept: only the bytes of the replaced text change.

Usage (from the root of simplibs-guide, where the docs/ folder is):
    python apply_conftest_4.py --dry-run
    python apply_conftest_4.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

CONFTEST = "docs/tests/templates/conftest.py.tmpl"
MANIFEST = "docs/structure/MANIFEST.toml"

EDITS: dict[str, list[tuple[str, str]]] = {
    CONFTEST: [
        (
            '"""A MENU of conftest blocks. Copy only the blocks the library needs; do not create an empty conftest.py.',
            '"""TODO(simplibs): A MENU of conftest blocks. Copy only the blocks the library needs, delete the rest and this header;\n'
            "do not create an empty conftest.py.",
        ),
        (
            "Every fixture and helper carries a one-line docstring: what it is for is not in its name.\n",
            "Every fixture and helper carries a one-line docstring: what it is for is not in its name.\n"
            "A place that depends on the library is marked TODO(simplibs).\n",
        ),
        (
            "from simplibs.style import styles_disabled  # <- the library whose switch the tests must not depend on",
            "from simplibs.style import styles_disabled  # TODO(simplibs): the library whose switch the tests must not depend on",
        ),
        (
            "REGISTRY_A, REGISTRY_B  # <- replace with the library's registries",
            "REGISTRY_A, REGISTRY_B  # TODO(simplibs): replace NAME and the registries with the library's own",
        ),
        (
            'ENVIRONMENT_NAMES = ("NO_COLOR", "FORCE_COLOR", "TERM")  # <- the variables the library reads',
            'ENVIRONMENT_NAMES = ("NO_COLOR", "FORCE_COLOR", "TERM")  # TODO(simplibs): the variables the library reads',
        ),
        (
            "from simplibs.actions import Action  # <- the base class whose instances the tests need",
            "from simplibs.actions import Action  # TODO(simplibs): the base class whose instances the tests need",
        ),
    ],
    MANIFEST: [
        (
            "#       empty  = the target is an empty file and there is no source\n"
            "# status: pending = the template still has to be adapted (tokens added, TODO(simplibs) put where the author writes); "
            "the generator skips it\n",
            "#       empty  = the target is an empty file and there is no source\n"
            "# Not listed on purpose: tests/templates/conftest.py.tmpl is a menu of blocks to copy from, "
            "not a file every library has (see section_testing_setup.md).\n",
        ),
        (
            'target = "tests/test_architecture.py"\n'
            'kind = "fill"\n'
            "\n"
            "[[template]]\n"
            'source = "tests/templates/conftest.py.tmpl"\n'
            'target = "tests/conftest.py"\n'
            'kind = "fill"\n'
            'status = "pending"                                # optional, only for a library that needs shared fixtures; '
            "its `# <- ...` places and the plain NAME still have to become TODO(simplibs) and a token",
            'target = "tests/test_architecture.py"\n'
            'kind = "fill"',
        ),
    ],
}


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

    for rel, edits in EDITS.items():
        path = root / rel
        if not path.exists():
            problems.append(f"{rel} does not exist")
            continue
        text = path.read_bytes().decode("utf-8")
        eol = "\r\n" if "\r\n" in text else "\n"
        original = text
        done = skipped = 0

        for old, new in edits:
            old, new = old.replace("\n", eol), new.replace("\n", eol)
            found = text.count(old)
            if new and new in text and (old in new or found == 0):
                skipped += 1
            elif found == 1:
                text = text.replace(old, new)
                done += 1
            else:
                problems.append(f"{rel}: '{old[:70]}' found {found}x (expected 1)")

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
