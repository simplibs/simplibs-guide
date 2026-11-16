import argparse
import os
import posixpath
import re
from pathlib import Path


# Run this script in the root of the repository (the folder that holds `docs/` and `src/`).
ROOT = Path(__file__).resolve().parent

TEMPLATES = "src/simplibs/guide/templates"

# Templates that the commands read move from `docs/` into the wheel: (old path, new path).
MOVES: list[tuple[str, str]] = [
    ("docs/structure/MANIFEST.toml", f"{TEMPLATES}/MANIFEST.toml"),
    ("docs/structure/templates/.gitignore.tmpl", f"{TEMPLATES}/files/.gitignore.tmpl"),
    ("docs/structure/templates/.gitattributes.tmpl", f"{TEMPLATES}/files/.gitattributes.tmpl"),
    ("docs/structure/templates/LICENSE.tmpl", f"{TEMPLATES}/files/LICENSE.tmpl"),
    ("docs/structure/templates/tests.yml.tmpl", f"{TEMPLATES}/files/tests.yml.tmpl"),
    ("docs/structure/templates/pyproject.toml.tmpl", f"{TEMPLATES}/files/pyproject.toml.tmpl"),
    ("docs/structure/templates/CHANGELOG.md.tmpl", f"{TEMPLATES}/files/CHANGELOG.md.tmpl"),
    ("docs/structure/templates/__init__.py.tmpl", f"{TEMPLATES}/files/__init__.py.tmpl"),
    ("docs/readme/templates/main_readmes/README_MAIN.md.tmpl", f"{TEMPLATES}/files/README_MAIN.md.tmpl"),
    ("docs/readme/templates/main_readmes/ABOUT_SIMPLIBS.md.tmpl", f"{TEMPLATES}/files/ABOUT_SIMPLIBS.md.tmpl"),
    ("docs/tests/templates/test_public_api.py.tmpl", f"{TEMPLATES}/files/test_public_api.py.tmpl"),
    ("docs/tests/templates/test_architecture.py.tmpl", f"{TEMPLATES}/files/test_architecture.py.tmpl"),
    ("docs/structure/templates/scripts/create_files.py.tmpl", f"{TEMPLATES}/scripts/create_files.py.tmpl"),
]

# Where the text of a moved file is edited: the new path (the script finds the file at its old path until it has moved).
MOVED_SOURCES = {new: old for old, new in MOVES}

# For every file (relative to this script): a list of (old text, new text). Each old text must occur exactly once.
EDITS: dict[str, list[tuple[str, str]]] = {
    # ------------------------------------------------------------------ the structure guide
    "docs/structure/README_GUIDE_STRUCTURE.md": [
        (
            "The files themselves are in [`templates/`](templates/), and [`MANIFEST.toml`](MANIFEST.toml) says which template becomes which file.",
            "The files themselves are in [`src/simplibs/guide/templates/`](../../src/simplibs/guide/templates/) (so that the commands of `simplibs-guide` find them after `pip install`), "
            "and [`MANIFEST.toml`](../../src/simplibs/guide/templates/MANIFEST.toml) there says which template becomes which file.",
        ),
        (
            "**Rule:** at upload nothing else lies in the root. Working files (the batches, the scripts, notes, old versions) live in `__DOC__/`, "
            "which every `.gitignore` leaves out ([chapter 6](#6-outside-the-repository)).",
            "**Rule:** at upload nothing else is **in the repository**. The working files are kept out of git: the script that unpacks a batch and the batch itself lie in the root "
            "under names that every `.gitignore` leaves out, and the rest (notes, old versions, the tools) lives in `__DOC__/` ([chapter 6](#6-outside-the-repository)).",
        ),
        (
            "| `__DOC__/`, `__NEW__/` | the author's drawers | the author | ❌ |",
            "| `__DOC__/`, `__NEW__/` | the author's drawers | the author | ❌ |\n"
            "| `_create_files.py`, `_create_files_batch.txt` | the unpacking script and its batch, the working files in the root | copied by the generator | ❌ |",
        ),
        (
            "* The generator fills in the year it **runs** in. If the first release is in a later year, change the number by hand.",
            "* The generator fills in the year it **runs** in. If the first release is in a later year, change the number by hand. "
            "The check before the upload compares the year with the year of the newest section of `CHANGELOG.md` and reports a difference; it changes nothing, and a difference you meant is yours to keep.",
        ),
        (
            "| `__DOC__/`, `__NEW__/` | the author's drawers | working files and drafts never belong to the library ([chapter 6](#6-outside-the-repository)); `__NEW__/` is a concept that is no longer used |",
            "| `__DOC__/`, `__NEW__/` | the author's drawers | working files and drafts never belong to the library ([chapter 6](#6-outside-the-repository)); `__NEW__/` is a concept that is no longer used |\n"
            "| `/_create_files*` | the unpacking script and its batch, in the root | working files that the generator puts in the root ([chapter 6](#6-outside-the-repository)); the slash keeps the line to the root |",
        ),
        (
            "**at upload none of them lies in the root**",
            "**none of them is committed**",
        ),
        (
            "It is private, and nothing in the guide or in a tool depends on it.",
            "It is private, and nothing in the guide or in a tool depends on it (the generator only makes the folder `__DOC__/_tools/` for the author's tools).",
        ),
        (
            "| a batch (`markdown_batch_NN.txt`) | many files in one text, split by lines `# >>> path` | next to the script that unpacks it | `__DOC__/` |\n"
            "| `script.py` / the unpacking script | creates the files of a batch | in the root | `__DOC__/` |\n"
            "| a patch (`patch_round_N.py`) | one correction of existing files | in the root; it runs once | `__DOC__/` |\n"
            "| `_create_code_zip.py` | packs a folder into a zip, to be handed over | in the folder it packs | `__DOC__/` |",
            "| `_create_files_batch.txt` | many files in one text, split by lines `# >>> path` | in the root, next to the script that unpacks it | stays in the root (left out by `.gitignore`); may go to `__DOC__/` |\n"
            "| `_create_files.py` | creates the files of a batch | in the root | the same |\n"
            "| an apply script (`apply_<topic>_<N>.py`) | one correction of existing files | in the root; it runs once | `__DOC__/` |\n"
            "| `_create_code_zip.py` | packs a folder into a zip without what git leaves out, to be handed over | `__DOC__/_tools/`, or a copy in the folder it packs | `__DOC__/_tools/` |",
        ),
        (
            "🟡 **Open, for the chapter on tools:** where the tools live in the end (the idea is commands of `simplibs-guide`), "
            "and whether the names of the working files are also on the lines of `.gitignore` as a safety net, in case one stays behind.",
            "The generator makes the two files of the root and the folders `__DOC__/` and `__DOC__/_tools/` for a new library. The `.gitignore` has the line `/_create_files*` for the two files, "
            "so a file that stays behind is not committed by mistake. *Why in the root:* the batch and the script are used in every session, so they lie where they are at hand; "
            "when they are in the way they go to `__DOC__/` and nothing else changes. What lies in `__DOC__/_tools/` (at first the packing script) is the author's, and the guide says only that the folder exists.",
        ),
        (
            "(all but `docs/`, which appears with the first helper README, [4.10](#410-docs)), and nothing else lies in the root.",
            "(all but `docs/`, which appears with the first helper README, [4.10](#410-docs)), and nothing else lies in the root "
            "except the two working files `_create_files.py` and `_create_files_batch.txt`.",
        ),
        (
            "- [ ] The root holds only the ten items; the working files lie in `__DOC__/` ([chapter 6](#6-outside-the-repository)).",
            "- [ ] The repository holds only the ten items; the working files are in `__DOC__/`, or in the root under names that `.gitignore` leaves out ([chapter 6](#6-outside-the-repository)).",
        ),
        (
            "Tools marked 🟡 are planned; they are written after this guide, so that they check what the guide says and not the other way round.",
            "The first version of the command `check` of `simplibs-guide` covers the first, second and fourth row, and from the third the agreement of the package version, the Python version and the year of `LICENSE`; "
            "the rest of `check_project` comes later. Tools marked 🟡 are planned; they are written after this guide, so that they check what the guide says and not the other way round.",
        ),
        (
            "* **Where the tools live.** The unpacking script, the packing script (`zip`, which is also meant to leave out everything that `.gitignore` names) and the generator are the author's working tools. "
            "Whether they become commands of `simplibs-guide`, and under which names, is decided in the chapter on tools. "
            "With it comes the question whether the names of the working files are also on the lines of `.gitignore`, as a safety net ([chapter 6](#6-outside-the-repository)).\n"
            "* **The generator.** What it asks (the name, a one-sentence description, the dependencies), how it behaves where a file already exists (`--force`, `--dry-run`), "
            "whether it runs `git init` (the proposal: only on request) and that it never creates `.venv`.\n"
            "* **The year in `LICENSE`.** The generator fills in the year it **runs** in, and the rule says the year of the first release; "
            "the two differ when a library is started in one year and released in the next ([4.3](#43-license)).",
            "* **The tools beyond the first ones.** The commands `new` (the generator) and `check`, the unpacking script and the packing script are decided. Still open: a command that renews the tools of an older library, "
            "a way to mark a deviation you meant so that `check` does not report it again, and the rest of `check_project`.",
        ),
    ],
    # ------------------------------------------------------------------ the code guide
    "docs/code/README_GUIDE_CODE.md": [
        (
            "The categories are in the\n[section](sections/section_code_validation_exceptions.md#which-exception).",
            "The categories are in the\n[section](sections/section_code_validation_exceptions.md#which-exception).\n\n"
            "*When not:* a library that stands before `exception` (level 00, such as `simplibs-guide`, which has no dependencies at all) defines its own base error with a plain-text message "
            "(in `simplibs-guide` it is `GuideError`). The rest of the rules stays: a `raise_…` in `_validations/`, and a message that says what happened and what to do next. "
            "*Why:* a tool that sets the other libraries up cannot depend on them.",
        ),
    ],
    # ------------------------------------------------------------------ the hub
    "docs/README_GUIDE.md": [
        (
            "the structure guide with its templates and `MANIFEST.toml`;",
            "the structure guide, with the templates and `MANIFEST.toml` of `src/simplibs/guide/templates/`;",
        ),
        (
            "the structure and release guides, MANIFEST.toml, templates/",
            "the structure and release guides, templates/scripts/ (the apply script)",
        ),
        (
            "`structure/MANIFEST.toml` says which template becomes which file of a new library.",
            "`src/simplibs/guide/templates/MANIFEST.toml` says which template becomes which file of a new library "
            "(the templates that the commands read live there, in the wheel; the templates that only the guide reads stay in `templates/` of their area).",
        ),
        (
            "are planned in `src/simplibs/guide/`; none exists yet.",
            "are planned in `src/simplibs/guide/`; none exists yet. The templates of the skeleton and `MANIFEST.toml`, which the generator reads, already live in `src/simplibs/guide/templates/`.",
        ),
    ],
    "docs/tests/README_GUIDE_TESTS.md": [
        (
            "| [templates/](templates/) | `conftest` (a menu of blocks), `test_public_api`, `test_architecture`; `tests.yml` and the `pyproject` test block are in "
            "[structure/templates/](../structure/templates/), `create_files` and `patch` in its [scripts/](../structure/templates/scripts/) | ✅ |",
            "| [templates/](templates/) | `conftest` (a menu of blocks) and the brief; `test_public_api`, `test_architecture`, `tests.yml` and the `pyproject` test block are among the templates "
            "of the skeleton in [src/simplibs/guide/templates/files/](../../src/simplibs/guide/templates/files/), `create_files` in its [scripts/](../../src/simplibs/guide/templates/scripts/) "
            "and `patch` in [structure/templates/scripts/](../structure/templates/scripts/) | ✅ |",
        ),
    ],
    "docs/readme/templates/DOCS_BRIEF.md.tmpl": [
        (
            "The README guides, the structure guide with `MANIFEST.toml`, and the release guide are attached.",
            "The README guides, the structure guide with the folder `src/simplibs/guide/templates/` (the templates and `MANIFEST.toml`), and the release guide are attached.",
        ),
    ],
    # ------------------------------------------------------------------ the moved files (edited at the new path)
    f"{TEMPLATES}/files/.gitignore.tmpl": [
        (
            "__DOC__/\n__NEW__/\n",
            "__DOC__/\n__NEW__/\n\n# The unpacking script and its batch (working files in the root, never committed)\n/_create_files*\n",
        ),
    ],
    f"{TEMPLATES}/scripts/create_files.py.tmpl": [
        (
            'BATCH_FILE = "batch.txt"                           #',
            'BATCH_FILE = "_create_files_batch.txt"             #',
        ),
    ],
    f"{TEMPLATES}/MANIFEST.toml": [
        (
            "# The sources are paths relative to the `docs/` folder of simplibs-guide. A target may contain tokens.",
            "# The sources are paths relative to this folder, `src/simplibs/guide/templates/`, which is part of the wheel: the commands find the templates after `pip install`. A target may contain tokens.",
        ),
        (
            "# Rules and reasons: README_GUIDE_STRUCTURE.md.",
            "# Rules and reasons: docs/structure/README_GUIDE_STRUCTURE.md.",
        ),
        (
            'YEAR = "the year of the first release of the library"',
            'YEAR = "the year the generator runs in (a later year of the first release is set by hand, and the check reports the difference)"',
        ),
        (
            'ABOUT = "the whole content of readme/templates/main_readmes/ABOUT_SIMPLIBS.md.tmpl, unchanged"',
            'ABOUT = "the whole content of files/ABOUT_SIMPLIBS.md.tmpl, unchanged"',
        ),
        (
            "#       empty  = the target is an empty file and there is no source",
            "#       empty  = the target is an empty file and there is no source\n"
            '# status = "pending" (an optional key): the template is not written yet, and the generator skips the entry until the key is removed.\n'
            "# [[folder]] = a folder that the generator makes although no file of the manifest lies in it (git stores no empty folder).",
        ),
        (
            "# Not listed on purpose: tests/templates/conftest.py.tmpl is a menu of blocks to copy from, not a file every library has (see section_testing_setup.md).",
            "# Not listed on purpose: docs/tests/templates/conftest.py.tmpl is a menu of blocks to copy from, not a file every library has (see section_testing_setup.md); "
            "docs/structure/templates/scripts/patch.py.tmpl is not copied into a library (it is the template of the apply scripts that the assistant writes).",
        ),
        ('source = "structure/templates/.gitignore.tmpl"', 'source = "files/.gitignore.tmpl"'),
        ('source = "structure/templates/.gitattributes.tmpl"', 'source = "files/.gitattributes.tmpl"'),
        ('source = "structure/templates/LICENSE.tmpl"', 'source = "files/LICENSE.tmpl"'),
        ('source = "structure/templates/tests.yml.tmpl"', 'source = "files/tests.yml.tmpl"'),
        ('source = "structure/templates/pyproject.toml.tmpl"', 'source = "files/pyproject.toml.tmpl"'),
        ('source = "structure/templates/CHANGELOG.md.tmpl"', 'source = "files/CHANGELOG.md.tmpl"'),
        ('source = "readme/templates/main_readmes/README_MAIN.md.tmpl"', 'source = "files/README_MAIN.md.tmpl"'),
        ('source = "structure/templates/__init__.py.tmpl"', 'source = "files/__init__.py.tmpl"'),
        ('source = "tests/templates/test_public_api.py.tmpl"', 'source = "files/test_public_api.py.tmpl"'),
        ('source = "tests/templates/test_architecture.py.tmpl"', 'source = "files/test_architecture.py.tmpl"'),
        (
            'target = "tests/test_architecture.py"\nkind = "fill"',
            'target = "tests/test_architecture.py"\nkind = "fill"\n'
            "\n"
            "[[template]]\n"
            'source = "scripts/create_files.py.tmpl"\n'
            'target = "_create_files.py"\n'
            'kind = "copy"\n'
            "\n"
            "[[template]]\n"
            'target = "_create_files_batch.txt"\n'
            'kind = "empty"\n'
            "\n"
            "[[template]]\n"
            'source = "scripts/create_code_zip.py.tmpl"\n'
            'target = "__DOC__/_tools/_create_code_zip.py"\n'
            'kind = "copy"\n'
            'status = "pending"\n'
            "\n"
            "[[folder]]\n"
            'target = "docs"\n'
            "\n"
            "[[folder]]\n"
            'target = "__DOC__/_tools"',
        ),
    ],
}

LINK = re.compile(r"\]\(([^)\s#]+)((?:#[^)\s]*)?)\)")
LINK_SUFFIXES = (".md", ".tmpl")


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


def current_path(name: str) -> Path | None:
    """The file where it is now: at its new path, or, before the move, at its old one."""
    if (ROOT / name).exists():
        return ROOT / name
    old = MOVED_SOURCES.get(name)
    if old and (ROOT / old).exists():
        return ROOT / old
    return None


def rewrite_links(text: str, file_name: str, link_map: dict[str, str]) -> tuple[str, int]:
    """Point every link that leads to a moved file at its new place; the anchor stays."""
    folder = posixpath.dirname(file_name)
    count = 0

    def replace(match: re.Match[str]) -> str:
        nonlocal count
        target = match.group(1)
        if re.match(r"^[a-z][a-z0-9+.-]*:", target):
            return match.group(0)
        resolved = posixpath.normpath(posixpath.join(folder, target))
        if resolved not in link_map:
            return match.group(0)
        count += 1
        return f"]({posixpath.relpath(link_map[resolved], folder)}{match.group(2)})"

    return LINK.sub(replace, text), count


def main() -> int:
    parser = argparse.ArgumentParser(description="Apply the edits and moves listed at the top of this script.")
    parser.add_argument("--dry-run", action="store_true", help="report what would happen, write nothing")
    arguments = parser.parse_args()

    problems: list[str] = []
    results: dict[Path, str] = {}
    lines: list[str] = []

    # 1. The edits of the texts.
    for name, pairs in EDITS.items():
        path = current_path(name)
        if path is None:
            problems.append(f"{name}: the file does not exist")
            continue

        original = path.read_bytes().decode("utf-8")
        eol = "\r\n" if "\r\n" in original else "\n"
        text, counts = original, {"done": 0, "skipped": 0, "failed": 0}

        for old, new in pairs:
            text, status = edit(text, fit(old, eol), fit(new, eol), name, problems)
            counts[status] += 1

        lines.append(f"{name}: {counts['done']} done, {counts['skipped']} already applied")
        if text != original:
            results[path] = text

    # 2. The moves must be possible: the old file is there and the new one is not, or the move is already made.
    pending_moves: list[tuple[Path, Path]] = []
    for old, new in MOVES:
        old_path, new_path = ROOT / old, ROOT / new
        if old_path.exists() and new_path.exists():
            problems.append(f"{old}: the file is at both the old and the new place ({new})")
        elif old_path.exists():
            pending_moves.append((old_path, new_path))
        elif not new_path.exists():
            problems.append(f"{old}: the file is at neither the old nor the new place")

    # 3. The links that lead to a moved file are pointed at its new place.
    link_map = {old: new for old, new in MOVES}
    moved_old = set(link_map)
    docs = ROOT / "docs"
    if docs.is_dir():
        for path in sorted(docs.rglob("*")):
            relative = path.relative_to(ROOT).as_posix()
            if not path.is_file() or path.suffix not in LINK_SUFFIXES or relative in moved_old:
                continue
            original = results.get(path) or path.read_bytes().decode("utf-8")
            text, count = rewrite_links(original, relative, link_map)
            if count:
                lines.append(f"{relative}: {count} links pointed at the new place")
                results[path] = text

    # Nothing is written while anything is wrong.
    if problems:
        print("Nothing was written. Problems:")
        for problem in problems:
            print(f"  - {problem}")
        return 1

    print("\n".join(lines))
    for old_path, new_path in pending_moves:
        print(f"Move: {old_path.relative_to(ROOT).as_posix()} -> {new_path.relative_to(ROOT).as_posix()}")
    if arguments.dry_run:
        print("\nDry run, nothing written.")
        return 0

    for path, text in results.items():
        path.write_bytes(text.encode("utf-8"))
        print(f"Patched: {path.relative_to(ROOT)}")

    for old_path, new_path in pending_moves:
        new_path.parent.mkdir(parents=True, exist_ok=True)
        os.replace(old_path, new_path)
        print(f"Moved: {new_path.relative_to(ROOT)}")
        # A folder that the move left empty is removed (never `docs/` itself).
        parent = old_path.parent
        while parent != docs and parent != ROOT and parent.is_dir() and not any(parent.iterdir()):
            parent.rmdir()
            print(f"Removed the empty folder: {parent.relative_to(ROOT)}")
            parent = parent.parent
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
