#!/usr/bin/env python3
"""apply_round6b_5.py: round 6, part b (edits 12, 13 and the brief line of edit 14).

Run it AFTER apply_conftest_4.py and apply_collab_3.py. Each step is skipped when it is already done.

  12. Block F, shared seeded test data (from the pilot `simplibs-extractor-css`):
      * tests/templates/conftest.py.tmpl: block F (a session fixture with a seeded random sample set) and its line in the header,
      * tests/sections/section_testing_setup.md: block F in the table of blocks, the rule about fixtures used by one file,
        and `fail_under` as confirmed by a local run (the CI run is still to be confirmed).
  13. collaboration/README_GUIDE_WORKFLOW.md: what a partial check in the sandbox is (shims of the dependencies,
      a stub of pytest, line coverage with `trace`), and that it is a rehearsal, not a proof.
  14. tests/templates/TESTS_BRIEF.md.tmpl: a line for the registries of another library this library registers into.
      (The DOMAINS skeleton of test_public_api, also from edit 14, is not here: it needs the pilot's file.)

Rules it keeps:
  * Every text to be replaced must be found exactly once (or be already replaced). Nothing is written
    until every check passes.
  * --dry-run only reports.
  * Line endings are kept: only the bytes of the replaced text change.

Usage (from the root of simplibs-guide, where the docs/ folder is):
    python apply_round6b_5.py --dry-run
    python apply_round6b_5.py
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

CONFTEST = "docs/tests/templates/conftest.py.tmpl"
SETUP = "docs/tests/sections/section_testing_setup.md"
WORKFLOW = "docs/collaboration/README_GUIDE_WORKFLOW.md"
BRIEF = "docs/tests/templates/TESTS_BRIEF.md.tmpl"

_LAST_OF_BLOCK_E = (
    "        FuncAction.__qualname__ = name\n"
    "        return FuncAction()\n"
    "\n"
    "    return _make\n"
)

_BLOCK_F = '''

# ----------------------------------------------------------------------
# F: shared seeded test data (session)
# ----------------------------------------------------------------------

import random

PIECES: list[str] = []  # TODO(simplibs): the small pieces the library's input is made of, damaged ones too (a stray closing brace for a stylesheet)


@pytest.fixture(scope="session")
def samples() -> list[str]:  # TODO(simplibs): a name that says what the samples are
    """A seeded set of short random inputs, many of them damaged on purpose: one set for every test that compares two ways of doing the same thing."""
    rng = random.Random(31)  # the same seed gives the same set on every machine
    return ["".join(rng.choice(PIECES) for _ in range(rng.randint(0, 14))) for _ in range(300)]
'''

_SANDBOX_NOTE = (
    "**A partial check is still possible** when the code under test is pure logic: the dependencies can be replaced by small shims and `pytest` by a stub, "
    "and the line coverage of that run can be measured with the standard library `trace`. "
    "It is a rehearsal, not a proof: the reply says what was measured (for example \"line coverage of `logic/`, with shims\") "
    "and that branch coverage, the real tools and the real libraries were not."
)

EDITS: dict[str, list[tuple[str, str]]] = {
    CONFTEST: [
        (
            "E: real minimal objects\n\nEvery fixture and helper carries",
            "E: real minimal objects\nF: shared seeded test data (session)\n\nEvery fixture and helper carries",
        ),
        (_LAST_OF_BLOCK_E, _LAST_OF_BLOCK_E + _BLOCK_F),
    ],
    SETUP: [
        (
            "  | **E** real minimal objects | tests need an instance of a class from another library (`Action`, `Rule`) |\n",
            "  | **E** real minimal objects | tests need an instance of a class from another library (`Action`, `Rule`) |\n"
            "  | **F** shared seeded test data (session) | several test files compare two ways of doing the same thing on one sample set |\n",
        ),
        (
            "* **A fixture used by a single file stays in that file.**",
            "* **A fixture used by a single file stays in that file.** "
            "(A registry fixture used only by the tests of one registration function lives in that function's test file; "
            "a seeded sample set that several files use is block F.)",
        ),
        (
            "the first CI run confirms that `pytest-cov` takes it from this file "
            "(a run below ends with a \"Required test coverage of 100% not reached\" line)",
            "a local run of the pilot confirmed that `pytest-cov` takes it from this file "
            "(a run below ends with a \"Coverage failure \u2026 fail-under=100\" line); the CI run is still to be confirmed",
        ),
    ],
    WORKFLOW: [
        (
            "The reply says plainly which of these were done. **The author's run is what proves the tests.**",
            _SANDBOX_NOTE + "\n\nThe reply says plainly which of these were done. **The author's run is what proves the tests.**",
        ),
    ],
    BRIEF: [
        (
            "- **Dependencies on other simplibs libraries and their testing tools** used here: *list*\n",
            "- **Dependencies on other simplibs libraries and their testing tools** used here: *list*\n"
            "- **Registries of another library this library registers into:** *list, or \"none\"*\n",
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
