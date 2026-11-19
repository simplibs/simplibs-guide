#!/usr/bin/env python3
"""Zip command, part 2: the small edits of the existing files of `simplibs-guide`.

Put the script in the root of the library (the folder that holds `src/`) and run it there, or pass --root.
Run it after the batch of new files (new_zip_command_batch.txt) has been split, since the edits import them.

* Each find-text must match exactly once, otherwise nothing is written (in any file).
* An edit whose new text is already in the file is skipped (already applied).
* --dry-run only reports what would happen.
* CRLF / LF of every file is kept.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

BASE = Path("src/simplibs/guide")

EDITS: list[tuple[Path, str, str, str]] = []


def edit(path: str, label: str, old: str, new: str) -> None:
    EDITS.append((BASE / path, label, old, new))


# ------------------------------------------------------------------ the parser
edit(
    "cli/_helpers/build_parser.py",
    "parser: import of the command",
    """from .run_new_command import run_new_command""",
    """from .run_new_command import run_new_command
from .run_zip_command import run_zip_command""",
)

edit(
    "cli/_helpers/build_parser.py",
    "parser: the command zip",
    """    check.set_defaults(handler=run_check_command)

    return parser""",
    """    check.set_defaults(handler=run_check_command)

    # 4. `zip`: a folder packed into a zip, without what git leaves out
    zip_command = commands.add_parser(
        "zip",
        help="pack a folder into a zip, without what git leaves out",
        description=(
            "Pack a folder into a zip, without what git leaves out. The paths in the zip start in the folder itself. "
            "The zip is named after the folder and put in the current folder, unless --output says another one."
        ),
    )
    zip_command.add_argument("folder", nargs="?", default=".", help="the folder to pack (default: the current folder)")
    zip_command.add_argument("-o", "--output", help="the zip to write (default: <folder name>.zip in the current folder)")
    zip_command.add_argument("--dry-run", action="store_true", help="only list the files; write nothing")
    zip_command.set_defaults(handler=run_zip_command)

    return parser""",
)

# ---------------------------------------------------------- the helpers of the cli
edit(
    "cli/_helpers/__init__.py",
    "cli helpers: import of the format",
    """from .build_parser import build_parser
from .format_findings import format_findings""",
    """from .build_parser import build_parser
from .format_archive_report import format_archive_report
from .format_findings import format_findings""",
)

edit(
    "cli/_helpers/__init__.py",
    "cli helpers: import of the command",
    """from .run_new_command import run_new_command


_DESIGN_NOTES""",
    """from .run_new_command import run_new_command
from .run_zip_command import run_zip_command


_DESIGN_NOTES""",
)

edit(
    "cli/_helpers/__init__.py",
    "cli helpers: registry rows",
    """| `format_scaffold_report` | Function | The report of the writing as lines of text.                             |""",
    """| `format_scaffold_report` | Function | The report of the writing as lines of text.                             |
| `run_zip_command`        | Function | The command `zip`: pack a folder into a zip, print what was packed.     |
| `format_archive_report`  | Function | The report of the packing as lines of text.                             |""",
)

edit(
    "cli/__init__.py",
    "cli: the notes name the third command",
    """`simplibs-guide new` and `simplibs-guide check` (and `python -m simplibs.guide <command>`)""",
    """`simplibs-guide new`, `simplibs-guide check` and `simplibs-guide zip` (and `python -m simplibs.guide <command>`)""",
)

edit(
    "cli/__init__.py",
    "cli: the registry of helpers",
    """The parser, the commands `new` and `check` and the printing; not exported.""",
    """The parser, the commands `new`, `check` and `zip` and the printing; not exported.""",
)

# ------------------------------------------------------------------- the logic
edit(
    "logic/__init__.py",
    "logic: the domain archive in the registry",
    """| `check`    | Folder | Lists what is not ready for the upload in a library folder.                          |""",
    """| `check`    | Folder | Lists what is not ready for the upload in a library folder.                          |
| `archive`  | Folder | Packs a folder into a zip, without what git leaves out.                              |""",
)

edit(
    "logic/__init__.py",
    "logic: the layering",
    """- `names` and `manifest` stand on their own;""",
    """- `names`, `manifest` and `archive` stand on their own;""",
)

# -------------------------------------------------------------------- the root
edit(
    "__init__.py",
    "root: import",
    """from .errors import GuideError
from .logic.check import Finding, check_library""",
    """from .errors import GuideError
from .logic.archive import ArchiveReport, archive_folder
from .logic.check import Finding, check_library""",
)

edit(
    "__init__.py",
    "root: __all__",
    """    "Finding",
    # names:""",
    """    "Finding",
    # archive: pack a folder into a zip
    "archive_folder",
    "ArchiveReport",
    # names:""",
)

edit(
    "__init__.py",
    "root: registry of logic",
    """What the tools do: the names, the manifest, the scaffold and the check.             |""",
    """What the tools do: the names, the manifest, the scaffold, check and zip.            |""",
)

edit(
    "__init__.py",
    "root: registry of cli",
    """The command line: `new` and `check`; the entry point `run_cli` is in here.          |""",
    """The command line: `new`, `check` and `zip`; the entry point `run_cli` is in here.   |""",
)


def detect_newline(raw: bytes) -> str:
    return "\r\n" if b"\r\n" in raw else "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", default=str(Path(__file__).resolve().parent), help="the folder that holds src/ (default: the folder of this script)")
    parser.add_argument("--dry-run", action="store_true", help="report only, write nothing")
    args = parser.parse_args()
    root = Path(args.root)

    texts: dict[Path, str] = {}
    newlines: dict[Path, str] = {}
    problems: list[str] = []
    applied: list[str] = []
    skipped: list[str] = []

    for relative, label, old, new in EDITS:
        path = root / relative
        if path not in texts:
            if not path.is_file():
                problems.append(f"{relative.as_posix()}: file not found")
                continue
            raw = path.read_bytes()
            newlines[path] = detect_newline(raw)
            texts[path] = raw.decode("utf-8").replace("\r\n", "\n")
        text = texts[path]
        if new in text:
            skipped.append(f"{relative.as_posix()}: {label}")
            continue
        count = text.count(old)
        if count != 1:
            problems.append(f"{relative.as_posix()}: {label}: find-text matches {count} times (expected 1)")
            continue
        texts[path] = text.replace(old, new, 1)
        applied.append(f"{relative.as_posix()}: {label}")

    for line in applied:
        print(f"  + {line}")
    for line in skipped:
        print(f"  = already applied: {line}")
    for line in problems:
        print(f"  ! {line}")

    if problems:
        print("Nothing written.")
        return 1
    if args.dry_run:
        print(f"Dry run: {len(applied)} edit(s) would be applied, {len(skipped)} already in place.")
        return 0
    if not applied:
        print("Nothing to do.")
        return 0

    for path, text in texts.items():
        path.write_bytes(text.replace("\n", newlines[path]).encode("utf-8"))
    print(f"Written: {len(applied)} edit(s) applied, {len(skipped)} already in place.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
