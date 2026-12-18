"""Makes the sets of the guide: one for each of the three threads of a library (code, tests and documentation) and one
for the whole guide, which any work that reads everything uses (the review of a library that already exists, among others).

The sets are the zips beside this script (`guide-set-code.zip`, `guide-set-tests.zip`, `guide-set-docs.zip` and
`guide-set-all.zip`). Each of the first three holds only the part of the guide that one thread needs, so that the author
hands over one file and the assistant reads nothing it has no use for; the set `all` holds the whole guide, the templates and the documentation of
the tool, but not the code of `src/`.
What goes into which set is the table `SETS` below, the one place to change.

Where it lives: in `docs/zips/` of the library `simplibs-guide`, next to the zips it makes. It finds the root of the library from its
own place, so it is not made to be moved; when it lies elsewhere it says where it expects itself.

Run it from any folder:
    python _create_guide_sets.py             makes the zips (a zip that is already right is left alone)
    python _create_guide_sets.py --dry-run   lists what would be packed and writes nothing
    python _create_guide_sets.py --check     compares the zips with the folders, writes nothing, and ends with 1 when a zip is
                                             missing or stale

The zips are the same on every machine for the same files: the text files are packed with LF line endings, the entries are sorted,
and their time, rights and compression are fixed. Only the standard library is used (Python 3.11 or newer).
"""
import argparse
import hashlib
import io
import json
import posixpath
import re
import sys
import tomllib
import zipfile
from pathlib import Path

# ======================================================================================================================
# What goes where
# ======================================================================================================================

# Increase it when the text of `START_HERE.md` changes in a way that the contents do not show: the zips then count as stale.
FORMAT = 2

TEMPLATES = "src/simplibs/guide/templates"

# The paths (a file or a whole folder, relative to the root of the library) that every set holds.
COMMON = [
    "README.md",
    "docs/README_GUIDE.md",
    "docs/README_GUIDE_INDEX.md",
    "docs/collaboration",
    "docs/structure",
]

# For every set: the paths that only it holds, and the files `START_HERE.md` tells to read (in this order, with the reason).
SETS = {
    "code": {
        "title": "the set for the code of a library",
        "thread": "writing the code of a library",
        "paths": [
            "docs/code",
            f"{TEMPLATES}/files/__init__.py.tmpl",
        ],
        "read": [
            ("docs/README_GUIDE.md", "the entrance: the three threads and where to start"),
            ("docs/collaboration/README_GUIDE_COLLABORATION.md", "how the author and the assistant work together"),
            ("docs/collaboration/README_GUIDE_WORKFLOW.md", "how files are handed over and changed"),
            ("docs/code/README_GUIDE_CODE.md", "the code guide, with its sections"),
            ("docs/code/templates/CODE_BRIEF.md.tmpl", "the brief of this thread"),
            ("docs/structure/README_GUIDE_STRUCTURE.md", "the structure guide (chapter 2 has the names)"),
        ],
    },
    "tests": {
        "title": "the set for the tests of a library",
        "thread": "writing the tests of a library",
        "paths": [
            "docs/tests",
            f"{TEMPLATES}/files/test_architecture.py.tmpl",
            f"{TEMPLATES}/files/test_public_api.py.tmpl",
            f"{TEMPLATES}/files/tests.yml.tmpl",
            f"{TEMPLATES}/files/pyproject.toml.tmpl",
        ],
        "read": [
            ("docs/README_GUIDE.md", "the entrance: the three threads and where to start"),
            ("docs/collaboration/README_GUIDE_COLLABORATION.md", "how the author and the assistant work together"),
            ("docs/collaboration/README_GUIDE_WORKFLOW.md", "how files are handed over and changed"),
            ("docs/tests/README_GUIDE_TESTS.md", "the tests guide, with its sections"),
            ("docs/tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md", "testing raisers and refusing functions"),
            ("docs/tests/templates/TESTS_BRIEF.md.tmpl", "the brief of this thread"),
        ],
    },
    "docs": {
        "title": "the set for the documentation and the upload of a library",
        "thread": "writing the documentation of a library and uploading it",
        "paths": [
            "docs/readme",
            f"{TEMPLATES}/MANIFEST.toml",
            f"{TEMPLATES}/files",
        ],
        "read": [
            ("docs/README_GUIDE.md", "the entrance: the three threads and where to start"),
            ("docs/collaboration/README_GUIDE_COLLABORATION.md", "how the author and the assistant work together"),
            ("docs/collaboration/README_GUIDE_WORKFLOW.md", "how files are handed over and changed"),
            ("docs/readme/README_GUIDE_MAIN_README.md", "the main README"),
            ("docs/readme/README_GUIDE_HELPER_READMES.md", "the helper READMEs"),
            ("docs/readme/templates/DOCS_BRIEF.md.tmpl", "the brief of this thread"),
            ("docs/structure/README_GUIDE_STRUCTURE.md", "the files around the code, which are copied and which filled in"),
            ("docs/structure/README_GUIDE_RELEASE.md", "the upload to GitHub and PyPI"),
        ],
    },
    "all": {
        "title": "the set of the whole guide",
        "thread": "any work that reads the whole guide: the review of a library that already exists, an audit, a question across the chapters",
        "about": (
            "This set holds the whole guide: every guide, every template and the documentation of the tool, without the code of "
            "`src/`. It is for work that reads everything, such as the audit of a library that already exists and the corrections "
            "that follow, or a question that crosses the chapters. The sets for the three threads of a new library are smaller; "
            "use one of them when the work belongs to one thread."
        ),
        "paths": [
            "docs/code",
            "docs/tests",
            "docs/readme",
            "docs/src",
            "docs/zips/README_ZIPS.md",
            TEMPLATES,
        ],
        "read": [
            ("docs/README_GUIDE.md", "the entrance: the three threads and where to start"),
            ("docs/collaboration/README_GUIDE_COLLABORATION.md", "how the author and the assistant work together"),
            ("docs/collaboration/README_GUIDE_WORKFLOW.md", "how files are handed over and changed, and the chapter on correcting an existing library"),
            ("docs/structure/README_GUIDE_STRUCTURE.md", "the files and folders around the code, and the names"),
            ("docs/code/README_GUIDE_CODE.md", "the code guide, with its sections"),
            ("docs/tests/README_GUIDE_TESTS.md", "the tests guide, with its sections"),
            ("docs/tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md", "testing raisers and refusing functions"),
            ("docs/readme/README_GUIDE_MAIN_README.md", "the main README"),
            ("docs/readme/README_GUIDE_HELPER_READMES.md", "the helper READMEs"),
            ("docs/structure/README_GUIDE_RELEASE.md", "the upload to GitHub and PyPI"),
        ],
    },
}

INDEX = ("docs/README_GUIDE_INDEX.md", "one sentence and a link per rule, to look a rule up")

SKIPPED_FOLDERS = {"__pycache__", "_old"}
SKIPPED_NAMES = {".DS_Store", "Thumbs.db"}
SKIPPED_SUFFIXES = {".pyc", ".pyo"}

LINK = re.compile(r"\]\(([^)\s]+)\)")

# ======================================================================================================================


def find_root() -> tuple[Path, Path | None]:
    """The folder of this script and the root of the library, or None when the script is not in `docs/zips/`."""
    here = Path(__file__).resolve().parent
    root = here.parents[1] if len(here.parents) > 1 else None
    if here.name == "zips" and here.parent.name == "docs" and root is not None and (root / "pyproject.toml").is_file():
        return here, root
    return here, None


def read_version(root: Path) -> str:
    return tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))["project"]["version"]


def collect(root: Path, paths: list[str]) -> tuple[dict[str, Path], list[str]]:
    """The files of the given paths (a file, or every file of a folder), and the paths that do not exist."""
    files: dict[str, Path] = {}
    missing: list[str] = []
    for relative in paths:
        path = root / relative
        if path.is_file():
            found = [path]
        elif path.is_dir():
            found = [item for item in sorted(path.rglob("*")) if item.is_file()]
        else:
            missing.append(relative)
            continue
        for item in found:
            name = item.relative_to(root).as_posix()
            if SKIPPED_FOLDERS & set(name.split("/")) or item.name in SKIPPED_NAMES or item.suffix in SKIPPED_SUFFIXES:
                continue
            files[name] = item
    return files, missing


def read_content(path: Path) -> bytes:
    """A text file with LF line endings, so that the zip is the same on every machine; anything else as it is."""
    data = path.read_bytes()
    try:
        return data.decode("utf-8").replace("\r\n", "\n").encode("utf-8")
    except UnicodeDecodeError:
        return data


def make_id(key: str, spec: dict, contents: dict[str, bytes]) -> str:
    """Twelve characters that change when anything in the set changes: its files, its table or the format of its start file."""
    digest = hashlib.sha256()
    digest.update(json.dumps({"format": FORMAT, "key": key, "title": spec["title"], "read": spec["read"]}, sort_keys=True).encode("utf-8"))
    for name in sorted(contents):
        digest.update(b"\0" + name.encode("utf-8") + b"\0")
        digest.update(contents[name])
    return digest.hexdigest()[:12]


def find_outside_links(root: Path, contents: dict[str, bytes]) -> dict[str, set[str]]:
    """The targets of the links of the set that exist in the library but are not in the set, with the files that link to them."""
    outside: dict[str, set[str]] = {}
    for name, data in contents.items():
        if not name.endswith(".md"):
            continue
        folder = posixpath.dirname(name)
        for target in LINK.findall(data.decode("utf-8", errors="replace")):
            target = target.split("#")[0].split("?")[0]
            if not target or "://" in target or target.startswith("mailto:"):
                continue
            resolved = posixpath.normpath(posixpath.join(folder, target))
            if resolved.startswith(".."):
                continue
            if resolved in contents or any(other.startswith(resolved + "/") for other in contents):
                continue
            if not (root / resolved).exists():
                continue  # a link that leads nowhere in the library is a matter for `simplibs-guide check`
            outside.setdefault(resolved, set()).add(name)
    return outside


def make_start(key: str, spec: dict, version: str, ident: str, contents: dict[str, bytes], outside: dict[str, set[str]]) -> str:
    lines = [
        f"# simplibs-guide: {spec['title']}",
        "",
        f"Version: {version}",
        f"Contents id: {ident}",
        "",
        "These are the guides of `simplibs-guide`, the manual for making a library of the micro-library system `simplibs`. "
        + spec.get(
            "about",
            f"This set holds what the thread for {spec['thread']} needs. The two other threads have sets of their own, "
            "so what belongs only to them is not here.",
        ),
        "",
        "## Where to start",
        "",
    ]
    reads = [*spec["read"], INDEX]
    lines += [f"{number}. `{path}`: {why}" for number, (path, why) in enumerate(reads, start=1)]

    lines += ["", "## What is inside", ""]
    for relative in [*COMMON, *spec["paths"]]:
        count = sum(1 for name in contents if name == relative or name.startswith(relative + "/"))
        lines.append(f"- `{relative}`: {count} file{'' if count == 1 else 's'}")

    lines += ["", "## What is not inside", ""]
    if outside:
        lines += [
            "A guide may link to a file that this set does not hold. When you need such a file, ask the author for it, "
            "and do not guess what it says. The links that lead out of this set point to:",
            "",
        ]
        groups: dict[str, list[str]] = {}
        for target in sorted(outside):
            folder, _, leaf = target.rpartition("/")
            groups.setdefault(folder, []).append(leaf)
        for folder, leaves in groups.items():
            where = f"`{folder}/`" if folder else "the root of the library"
            lines.append(f"- {where}: " + ", ".join(f"`{leaf}`" for leaf in leaves))
    else:
        lines.append("Every link between the files of this set leads to a file of this set.")

    lines += [
        "",
        "## Is this set up to date?",
        "",
        "The version above is the version of `simplibs-guide` that the set was made from, and the id changes with every change of "
        "any file of the set. The author can compare the set with the guide by running `python docs/zips/_create_guide_sets.py --check`.",
        "",
    ]
    return "\n".join(lines)


def build_zip(start: str, contents: dict[str, bytes]) -> bytes:
    buffer = io.BytesIO()
    with zipfile.ZipFile(buffer, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for name, data in [("START_HERE.md", start.encode("utf-8")), *sorted(contents.items())]:
            info = zipfile.ZipInfo(name, date_time=(1980, 1, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.create_system = 3
            info.external_attr = 0o644 << 16
            archive.writestr(info, data, compresslevel=9)
    return buffer.getvalue()


def judge_zip(path: Path, names: list[str], ident: str, version: str) -> str | None:
    """None when the zip is right, else the reason why it is not."""
    if not path.is_file():
        return "missing"
    try:
        with zipfile.ZipFile(path) as archive:
            found = archive.namelist()
            start = archive.read("START_HERE.md").decode("utf-8")
    except (zipfile.BadZipFile, KeyError, UnicodeDecodeError):
        return "stale: it cannot be read or has no START_HERE.md"
    made_for = re.search(r"^Version: (\S+)$", start, re.MULTILINE)
    its_id = re.search(r"^Contents id: (\S+)$", start, re.MULTILINE)
    if made_for is None or made_for.group(1) != version:
        return f"stale: made for version {made_for.group(1) if made_for else '?'}, the library is {version}"
    if found != names or its_id is None or its_id.group(1) != ident:
        return "stale: its files differ from the folders of the library"
    return None


def size_kb(number: int) -> int:
    return -(-number // 1024)


def main() -> int:
    parser = argparse.ArgumentParser(description="Make the sets of the guide: one for each thread of a library and one for a review.")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="list what would be packed, write nothing")
    mode.add_argument("--check", action="store_true", help="compare the zips with the folders; end with 1 when one is missing or stale")
    arguments = parser.parse_args()

    here, root = find_root()
    if root is None:
        print(f"This script belongs in `docs/zips/` of the library `simplibs-guide`, and it lies in {here}.")
        print("It finds the root of the library from its own place: put it back, or fix the path in `find_root`.")
        return 2

    version = read_version(root)
    problems: list[str] = []
    plans: dict[str, tuple[dict, dict[str, bytes]]] = {}
    for key, spec in SETS.items():
        files, missing = collect(root, [*COMMON, *spec["paths"]])
        problems += [f"{key}: the path does not exist: {relative}" for relative in missing]
        problems += [f"{key}: the file to read is not in the set: {path}" for path, _ in [*spec["read"], INDEX] if path not in files]
        plans[key] = (spec, {name: read_content(path) for name, path in files.items()})
    if problems:
        print("Nothing was done. Problems:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print(f"simplibs-guide {version}")
    stale = 0
    for key, (spec, contents) in plans.items():
        path = here / f"guide-set-{key}.zip"
        ident = make_id(key, spec, contents)
        names = ["START_HERE.md", *sorted(contents)]

        if arguments.check:
            reason = judge_zip(path, names, ident, version)
            print(f"{path.name}: {'up to date' if reason is None else reason}")
            stale += reason is not None
            continue

        data = build_zip(make_start(key, spec, version, ident, contents, find_outside_links(root, contents)), contents)
        if path.is_file() and path.read_bytes() == data:
            status = "unchanged"
        elif arguments.dry_run:
            status = "would be written"
        else:
            status = "updated" if path.is_file() else "created"
            path.write_bytes(data)
        print(f"{path.name}: {len(names)} files, {size_kb(len(data))} KB, id {ident}, {status}")

    if arguments.check and stale:
        print(f"{stale} of {len(plans)} sets need to be made again: run this script without --check.")
    if arguments.dry_run:
        print("Dry run, nothing written.")
    return 1 if stale else 0


if __name__ == "__main__":
    sys.exit(main())
