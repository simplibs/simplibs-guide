import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent

# For every file (relative to this script): a list of (old text, new text). Each old text must occur exactly once.
EDITS: dict[str, list[tuple[str, str]]] = {
    # The three import lines were broken in two by a refactoring of the editor: `from .<name> import ...` became
    # `from src.simplibs.guide.templates.code` and the rest of the line moved to the next one.
    "docs/code/templates/init.py.tmpl": [
        (
            "from src.simplibs.guide.templates.code\n<file_one> import <file_one>",
            "from .<file_one> import <file_one>",
        ),
        (
            "from src.simplibs.guide.templates.code\n<file_two> import <file_two>",
            "from .<file_two> import <file_two>",
        ),
        (
            "from src.simplibs.guide.templates.code\n<group_one> import (",
            "from .<group_one> import (",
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
