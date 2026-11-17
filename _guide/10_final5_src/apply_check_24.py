import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent

# For every file (relative to this script): a list of (old text, new text). Each old text must occur exactly once.
EDITS: dict[str, list[tuple[str, str]]] = {
    "src/simplibs/guide/cli/_helpers/__init__.py": [
        (
            "from .build_parser import build_parser\nfrom .format_scaffold_report import format_scaffold_report\nfrom .run_new_command import run_new_command",
            "from .build_parser import build_parser\nfrom .format_findings import format_findings\nfrom .format_scaffold_report import format_scaffold_report\nfrom .run_check_command import run_check_command\nfrom .run_new_command import run_new_command",
        ),
        (
            "| `run_new_command`        | Function | The command `new`: show the names, ask, make the files, print the report. |",
            "| `run_new_command`        | Function | The command `new`: show the names, ask, make the files, print the report. |\n"
            "| `run_check_command`      | Function | The command `check`: check a folder, print the findings and the points for the hand. |\n"
            "| `format_findings`        | Function | The findings of a check as lines of text.                               |",
        ),
    ],
    "src/simplibs/guide/cli/_helpers/build_parser.py": [
        (
            "from .run_new_command import run_new_command\n\n\ndef build_parser",
            "from .run_check_command import run_check_command\nfrom .run_new_command import run_new_command\n\n\ndef build_parser",
        ),
        (
            "    new.set_defaults(handler=run_new_command)\n",
            "    new.set_defaults(handler=run_new_command)\n"
            "\n"
            "    # 3. `check`: what is not ready for the upload; it changes nothing\n"
            "    check = commands.add_parser(\n"
            "        \"check\",\n"
            "        help=\"list what is not ready for the upload in a library folder\",\n"
            "        description=\"Check a library folder against the templates and the facts of the checklist. Nothing is changed.\",\n"
            "    )\n"
            "    check.add_argument(\"folder\", nargs=\"?\", default=\".\", help=\"the folder of the library (default: the current folder)\")\n"
            "    check.set_defaults(handler=run_check_command)\n",
        ),
    ],
    "src/simplibs/guide/cli/__init__.py": [
        (
            "The command line of the library: `simplibs-guide new` (and `python -m simplibs.guide new`).",
            "The command line of the library: `simplibs-guide new` and `simplibs-guide check` (and `python -m simplibs.guide <command>`).",
        ),
        (
            "The parser, the command `new` and the printing; not exported.",
            "The parser, the commands `new` and `check` and the printing; not exported.",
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
