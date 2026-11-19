import argparse
from pathlib import Path


ROOT = Path(__file__).resolve().parent

# For every file (relative to this script): a list of (old text, new text). Each old text must occur exactly once.
EDITS: dict[str, list[tuple[str, str]]] = {
    'src/simplibs/guide/__main__.py': [
        (
            'from .cli import run_cli\n',
            (
                'from .cli import run_cli\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# __main__ — `python -m simplibs.guide`\n'
                '\n'
                '## Purpose\n'
                'The same command as `simplibs-guide`, for an environment where the script folder is not on the path. It only passes\n'
                'the exit code of `run_cli` on.\n'
                '\n'
                '## The Guard\n'
                'Importing the module must not start the command, so the call stands behind `if __name__ == "__main__"`. That is why\n'
                'this file is the one whose notes do not stand last.\n'
                '"""\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/MANUAL_CHECKS.py': [
        (
            '"""The points of the upload checklist ("Ready for upload", chapter 8 of the structure guide) that no tool can answer. The command prints them after every check, with or without findings."""',
            (
                '"""The points of the upload checklist ("Ready for upload", chapter 8 of the structure guide) that no tool can answer. The command prints them after every check, with or without findings."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# MANUAL_CHECKS — What No Tool Can Answer\n'
                '\n'
                '## Purpose\n'
                'The points of the checklist "Ready for upload" (chapter 8 of the structure guide) that a check cannot decide: the real\n'
                'date, a green CI, the content of the wheel, a secret in the history. The command prints them after every check, so a\n'
                'clean result of the tool is never taken for the whole checklist.\n'
                '\n'
                '## When a Point Leaves\n'
                'A point is removed from here when a check starts to answer it.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/CHECKED_DOCUMENTS.py': [
        (
            '"""The two documents that are searched for comments and placeholders: the ones a reader meets first."""',
            (
                '"""The two documents that are searched for comments and placeholders: the ones a reader meets first."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# CHECKED_DOCUMENTS — the Two Pages a Reader Sees First\n'
                '\n'
                '## Purpose\n'
                'A comment or a placeholder is looked for only in the README and the CHANGELOG. In a source file, a guide or a template\n'
                'they are meant (the templates are full of them), so searching there would only make noise.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/COMMENT_PATTERN.py': [
        (
            '"""The start of an HTML comment."""',
            (
                '"""The start of an HTML comment."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# COMMENT_PATTERN — the Start of a Comment\n'
                '\n'
                '## Purpose\n'
                'Only the start `<!--` is searched, not the whole comment: a comment can run over many lines, and one start is enough\n'
                'to say that the guidance of the template was left in the file.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/LICENSE_YEAR_PATTERN.py': [
        (
            '"""The line of the licence with the year; the group is the year."""',
            (
                '"""The line of the licence with the year; the group is the year."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# LICENSE_YEAR_PATTERN — the Year of the License\n'
                '\n'
                '## Purpose\n'
                'The four digits after `Copyright (c) `. The line stands once in `LICENSE`, so the first match is the year.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/PLACEHOLDER_PATTERN.py': [
        (
            '"""A `<PLACEHOLDER>`: a word or words in angle brackets, without a slash, an attribute or a known HTML tag. A link in angle brackets (`<https://…>`) has characters that this pattern does not allow."""',
            (
                '"""A `<PLACEHOLDER>`: a word or words in angle brackets, without a slash, an attribute or a known HTML tag. A link in angle brackets (`<https://…>`) has characters that this pattern does not allow."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# PLACEHOLDER_PATTERN — a Word in Angle Brackets\n'
                '\n'
                '## Purpose\n'
                'The templates mark the places the author fills with `<a word or words>`. The pattern takes angle brackets around\n'
                'words, and refuses a slash, an attribute and the HTML tags that a README really uses (`<br>`, `<details>`, …).\n'
                '\n'
                '## The Price\n'
                'A tag that is not on the list is taken for a placeholder. The finding then asks the author to look; the tool has no\n'
                'way to be told that something is meant.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/PYTHON_PATTERNS.py': [
        (
            '"""The places where a Python version is written: the lowest version of `requires-python`, the README badge, the sentence *Requires Python*, the matrix of `tests.yml`, a version inside it, and a classifier."""',
            (
                '"""The places where a Python version is written: the lowest version of `requires-python`, the README badge, the sentence *Requires Python*, the matrix of `tests.yml`, a version inside it, and a classifier."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# PYTHON_PATTERNS — Six Places, Six Patterns\n'
                '\n'
                '## Purpose\n'
                'A Python version is written in text of different kinds: TOML (`floor`, `classifier`), a badge and a sentence of\n'
                'Markdown (`badge`, `requires`), and YAML (`matrix`). One pattern for each place finds the numbers, and `version`\n'
                'reads the numbers out of the list the matrix found. The checks then compare the numbers, not the formats.\n'
                '\n'
                '## Why Not a Parser\n'
                'Only the lowest version and the list of versions are compared, and a parser for three formats would cost more than\n'
                'six small patterns. A place that is written in a shape the pattern does not know is simply not compared.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/RELEASE_HEADING_PATTERN.py': [
        (
            '"""The heading of a release, `## [0.1.0] - 2026-01-31`: the first group is the version, the second the year (`None` while the date is not written yet)."""',
            (
                '"""The heading of a release, `## [0.1.0] - 2026-01-31`: the first group is the version, the second the year (`None` while the date is not written yet)."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# RELEASE_HEADING_PATTERN — a Release of the CHANGELOG\n'
                '\n'
                '## Purpose\n'
                'The heading `## [version] - date`. The date is optional (`None` until it is written), so a release that is not dated\n'
                'yet is still read. The newest release stands first, so `search` gives the one that matters.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/TODO_PATTERN.py': [
        (
            '"""A `TODO(simplibs)`: something the template left for the author."""',
            (
                '"""A `TODO(simplibs)`: something the template left for the author."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# TODO_PATTERN — One Word for Unfinished\n'
                '\n'
                '## Purpose\n'
                '`TODO(simplibs)` is written the same in every template, so one search finds all of them. The word in brackets keeps\n'
                "the author's own `TODO` of another kind out of the findings.\n"
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/TOKEN_LEFT_PATTERN.py': [
        (
            '"""A token that the generator left or the author brought back: capital letters between two `@@`."""',
            (
                '"""A token that the generator left or the author brought back: capital letters between two `@@`."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# TOKEN_LEFT_PATTERN — a Token That Was Not Filled\n'
                '\n'
                '## Purpose\n'
                'Finds `@@NAME@@` in a finished file. It has the shape of `TOKEN_PATTERN` of the scaffold, but is a copy: a domain\n'
                'never imports the `_helpers` of another one, and this pattern only finds, while the other one is part of filling.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/make_finding.py': [
        (
            '    return {"id": f"{check}:{path}", "check": check, "path": path, "message": message}',
            (
                '    return {"id": f"{check}:{path}", "check": check, "path": path, "message": message}\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# make_finding — a Problem with a Name That Stays\n'
                '\n'
                '## Purpose\n'
                'The one place where a `Finding` is made, so every check gives it the same keys. The id is `<check>:<path>`. It holds\n'
                'no number and no text of the message, so the same problem has the same id in every run and the lists can be compared.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/read_pyproject.py': [
        (
            '        return None',
            (
                '        return None\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# read_pyproject — a Broken File Is a Finding, Not a Crash\n'
                '\n'
                '## Purpose\n'
                'Reads the text as TOML and gives `None` when it is not valid TOML. What `None` means is decided by each check:\n'
                '`check_version_agrees` reports the unreadable file, `check_python_agrees` has nothing to compare and says nothing.\n'
                '\n'
                '## What It Does Not Check\n'
                'Only the syntax. The shape of the content (is `[project]` a table) is the business of `get_project_table`.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/scan_texts.py': [
        (
            '    return findings',
            (
                '    return findings\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# scan_texts — One Finding per File\n'
                '\n'
                '## Purpose\n'
                'The searches for a token, a TODO, a comment and a placeholder differ only in the pattern, so they share this loop.\n'
                'One finding per file keeps the list short; it says how many matches there are and shows the first one.\n'
                '\n'
                '## The Line\n'
                'The line number is counted by the newline character, and the line that is shown is cut out by the same character.\n'
                '`splitlines` is not used: it also breaks at a form feed or a lone carriage return, and it would show another line\n'
                'than the one that was counted.\n'
                '"""'
            ),
        ),
        (
            'first = text.splitlines()[line - 1].strip()[:60]',
            'first = text.split("\\n")[line - 1].strip()[:60]',
        ),
    ],
    'src/simplibs/guide/logic/check/_validations/validate_library_folder_exists.py': [
        (
            '        raise_check_folder_missing_error(folder)',
            (
                '        raise_check_folder_missing_error(folder)\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# validate_library_folder_exists — a Wrong Path Is Named First\n'
                '\n'
                '## Purpose\n'
                '`is_dir` is false for a path that does not exist and for a file alike, and both are the same mistake of the person\n'
                'who typed the path. The error names the path before any file inside it is read.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/manifest/_helpers/PENDING_STATUS.py': [
        (
            '"""The only value of the key `status`: the template is not written yet and the generator skips the entry."""',
            (
                '"""The only value of the key `status`: the template is not written yet and the generator skips the entry."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# PENDING_STATUS — a Template That Is Not Written Yet\n'
                '\n'
                '## Purpose\n'
                '`status = "pending"` in the manifest marks a template whose file does not exist yet. The loader and the validation\n'
                'both need the word, so it stands in one place.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/manifest/_helpers/TEMPLATE_KINDS.py': [
        (
            '"""The kinds of an entry: `copy` (byte for byte), `tokens` (tokens filled in), `fill` (tokens filled in, `TODO(simplibs)` left), `empty` (an empty file, no source)."""',
            (
                '"""The kinds of an entry: `copy` (byte for byte), `tokens` (tokens filled in), `fill` (tokens filled in, `TODO(simplibs)` left), `empty` (an empty file, no source)."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# TEMPLATE_KINDS — the Four Ways to Make a File\n'
                '\n'
                '## Purpose\n'
                '`copy`, `tokens`, `fill` and `empty` are listed once, so the validation and its error message cannot name different\n'
                'sets.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/names/_helpers/LIBRARY_PREFIX.py': [
        (
            '"""The start of the name of every library of the system, and so of the name of its folder."""',
            (
                '"""The start of the name of every library of the system, and so of the name of its folder."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# LIBRARY_PREFIX — the Prefix of Every Folder\n'
                '\n'
                '## Purpose\n'
                '`simplibs-` starts the name of every library folder. The derivation and the validation both cut it off, so the word\n'
                'stands in one place.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/names/_helpers/NAME_PATTERN.py': [
        (
            '"""The shape of `NAME`: it begins with a letter and holds lowercase letters and digits, in words joined by single hyphens."""',
            (
                '"""The shape of `NAME`: it begins with a letter and holds lowercase letters and digits, in words joined by single hyphens."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# NAME_PATTERN — the Shape of a Name\n'
                '\n'
                '## Purpose\n'
                'A name begins with a letter and holds lowercase letters and digits in words joined by single hyphens, as chapter 2\n'
                'of the structure guide says.\n'
                '\n'
                '## `fullmatch`\n'
                'The pattern is used with `fullmatch`, never `match`: with `$` a name that ends with a newline would pass.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/scaffold/_helpers/ABOUT_SOURCE.py': [
        (
            '"""The template, relative to the templates folder, whose whole content is the token `ABOUT`."""',
            (
                '"""The template, relative to the templates folder, whose whole content is the token `ABOUT`."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# ABOUT_SOURCE — the One Template That Is Not in the Manifest\n'
                '\n'
                '## Purpose\n'
                'The about text is not a file of the library: it is the content of the token `ABOUT`, which the README template\n'
                'contains. So it is read from its own place and is not listed in `MANIFEST.toml`.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/scaffold/_helpers/TOKEN_PATTERN.py': [
        (
            '"""A token: capital letters between two `@@`; the group is its name. A bare `@@` in a text is not a token."""',
            (
                '"""A token: capital letters between two `@@`; the group is its name. A bare `@@` in a text is not a token."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# TOKEN_PATTERN — What Is a Token\n'
                '\n'
                '## Purpose\n'
                '`@@`, capital letters and `@@`. No digits and no underscore, so a token is a plain word (`NAME`, `IMPORT`, …) and a\n'
                'stray `@@` in a text is not taken for one. A token that is not on the list of the manifest is an error, never left in\n'
                'the file.\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/check_python_agrees.py': [
        (
            'from ._helpers import PYTHON_PATTERNS, make_finding, read_pyproject\n',
            'from ._helpers import PYTHON_PATTERNS, get_project_table, make_finding, read_pyproject\n',
        ),
        (
            '    project = data.get("project", {})\n',
            '    project = get_project_table(data)\n',
        ),
        (
            '        listed = {found for entry in project.get("classifiers", []) for found in',
            (
                '        classifiers = project.get("classifiers", [])\n'
                '        listed = {found for entry in (classifiers if isinstance(classifiers, list) else []) for found in'
            ),
        ),
        (
            'says a different number is.\n',
            (
                'says a different number is.\n'
                '\n'
                '## A Damaged File\n'
                'A `[project]` that is not a table, or `classifiers` that are not a list, count as empty. The comparison then ends in a\n'
                'finding about the missing lowest version, never in a crash.\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/check_version_agrees.py': [
        (
            'from ._helpers import RELEASE_HEADING_PATTERN, make_finding, read_pyproject\n',
            'from ._helpers import RELEASE_HEADING_PATTERN, get_project_table, make_finding, read_pyproject\n',
        ),
        (
            '    version = data.get("project", {}).get("version")\n',
            '    version = get_project_table(data).get("version")\n',
        ),
        (
            'tag and the GitHub Release are outside the folder, so they stay in the manual list.\n',
            (
                'tag and the GitHub Release are outside the folder, so they stay in the manual list.\n'
                '\n'
                '## A Damaged File\n'
                'If `[project]` is not a table there is no `version`, and the finding says that `version` is `None`.\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/__init__.py': [
        (
            'from .IGNORED_FOLDERS import IGNORED_FOLDERS\n',
            (
                'from .IGNORED_FOLDERS import IGNORED_FOLDERS\n'
                'from .IGNORED_ROOT_FOLDERS import IGNORED_ROOT_FOLDERS\n'
            ),
        ),
        (
            'from .is_working_file import is_working_file\n',
            (
                'from .get_project_table import get_project_table\n'
                'from .is_working_file import is_working_file\n'
            ),
        ),
        (
            '| `IGNORED_FOLDERS`         | Constant | The folders that are not part of the repository and are not read.        |\n',
            (
                '| `IGNORED_FOLDERS`         | Constant | The folders that are not part of the repository, at any depth.           |\n'
                '| `IGNORED_ROOT_FOLDERS`    | Constant | The folders that are not part of the repository, in the root only.       |\n'
            ),
        ),
        (
            '| `is_working_file`         | Function | Whether a path is a working file, which is not in the repository.        |\n',
            (
                '| `get_project_table`       | Function | The table `[project]` of `pyproject.toml`, empty if it is damaged.       |\n'
                '| `is_working_file`         | Function | Whether a path is a working file, which is not in the repository.        |\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/scaffold/write_scaffold.py': [
        (
            (
                '    # 2. The folders that no file would make\n'
                '    for folder in plan["folders"]:\n'
                '        if not (root / folder).is_dir():\n'
                '            report["folders"].append(folder)\n'
                '            if not dry_run:\n'
                '                (root / folder).mkdir(parents=True, exist_ok=True)\n'
                '\n'
                '    # 3. The files: an existing one is skipped, unless `force` says to overwrite it\n'
                '    for target, content in plan["files"].items():\n'
                '        path = root / target\n'
                '        if path.exists():\n'
                '            if not force:\n'
                '                report["skipped"].append(target)\n'
                '                continue\n'
                '            report["overwritten"].append(target)\n'
                '        else:\n'
                '            report["created"].append(target)\n'
                '        if not dry_run:\n'
                '            path.parent.mkdir(parents=True, exist_ok=True)\n'
                '            path.write_bytes(content)\n'
            ),
            (
                '    try:\n'
                '        # 2. The folders that no file would make\n'
                '        for folder in plan["folders"]:\n'
                '            if not (root / folder).is_dir():\n'
                '                report["folders"].append(folder)\n'
                '                if not dry_run:\n'
                '                    (root / folder).mkdir(parents=True, exist_ok=True)\n'
                '\n'
                '        # 3. The files: an existing one is skipped, unless `force` says to overwrite it\n'
                '        for target, content in plan["files"].items():\n'
                '            path = root / target\n'
                '            if path.exists():\n'
                '                if not force:\n'
                '                    report["skipped"].append(target)\n'
                '                    continue\n'
                '                report["overwritten"].append(target)\n'
                '            else:\n'
                '                report["created"].append(target)\n'
                '            if not dry_run:\n'
                '                path.parent.mkdir(parents=True, exist_ok=True)\n'
                '                path.write_bytes(content)\n'
                '    except OSError as error:\n'
                '        # 4. The disk refused: a message with the way out, not a traceback\n'
                '        raise_write_failed_error(str(error.filename or root), error.strerror or str(error))\n'
            ),
        ),
        (
            'from ._validations import validate_no_target_conflicts\n',
            'from ._validations import raise_write_failed_error, validate_no_target_conflicts\n',
        ),
        (
            '(a file where a folder belongs, or the other way round).\n',
            '(a file where a folder belongs, or the other way round), or if the disk refuses a write.\n',
        ),
        (
            '## Bytes\n',
            (
                '## A Refused Write\n'
                'A folder without rights, a full disk or a path in place of the folder end in an `OSError`. It becomes a `GuideError`\n'
                'that names the path and says that the next run skips what was already written.\n'
                '\n'
                '## Bytes\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/scaffold/_validations/__init__.py': [
        (
            'from .raise_unknown_token_error import raise_unknown_token_error\n',
            (
                'from .raise_unknown_token_error import raise_unknown_token_error\n'
                'from .raise_write_failed_error import raise_write_failed_error\n'
            ),
        ),
        (
            '| `raise_about_missing_error`    | Function | The template of the about text does not exist.                       |\n',
            (
                '| `raise_about_missing_error`    | Function | The template of the about text does not exist.                       |\n'
                '| `raise_write_failed_error`     | Function | The disk refused to write a folder or a file of the library.         |\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/scaffold/_validations/validate_no_target_conflicts.py': [
        (
            '    # 1. Every part of a path but the last must be a folder, or must not exist\n',
            (
                '    # 1. The folder of the library itself must be a folder, or must not exist\n'
                '    if root.exists() and not root.is_dir():\n'
                '        raise_target_conflict_error(str(root), "it is a file, but a folder is needed")\n'
                '\n'
                '    # 2. Every part of a path but the last must be a folder, or must not exist\n'
            ),
        ),
        (
            '    # 2. The last part of a folder must be a folder',
            '    # 3. The last part of a folder must be a folder',
        ),
        (
            'GuideError: If a part of a path exists as a file',
            'GuideError: If the folder of the library or a part of a path exists as a file',
        ),
        (
            'are looked for first.\n',
            (
                'are looked for first.\n'
                '\n'
                '## The Folder Itself\n'
                'The parts of a path are taken below the root, so a file that stands in the place of the library folder would pass\n'
                'them. It is looked at first.\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/scaffold/scaffold_library.py': [
        (
            'the templates are broken, or a path clashes with something on the disk.',
            'the templates are broken, a path clashes with something on the disk, or the disk refuses a write.',
        ),
    ],
    'src/simplibs/guide/cli/_helpers/run_new_command.py': [
        (
            'the templates are broken, or a path clashes with something on the disk.',
            'the templates are broken, a path clashes with something on the disk, or the disk refuses a write.',
        ),
    ],
    'src/simplibs/guide/logic/manifest/_validations/validate_relative_path.py': [
        (
            'from pathlib import PurePosixPath\n',
            'from pathlib import PurePosixPath, PureWindowsPath\n',
        ),
        (
            'is absolute, has a backslash or leaves the folder with `..`.',
            'is absolute, has a drive, has a backslash or leaves the folder with `..`.',
        ),
        (
            '    # 2. Relative, with `/`, and inside the folder\n',
            '    # 2. Relative, with `/`, without a drive, and inside the folder\n',
        ),
        (
            'if path.is_absolute() or "\\\\" in value or ".." in path.parts:',
            'if path.is_absolute() or PureWindowsPath(value).drive or "\\\\" in value or ".." in path.parts:',
        ),
        (
            'is a relative path written with `/`, without `..`")',
            'is a relative path written with `/`, without `..` or a drive like `C:`")',
        ),
        (
            'climbs out with `..` would write or read somewhere else, so it is stopped at the manifest.\n',
            (
                'climbs out with `..` would write or read somewhere else, so it is stopped at the manifest.\n'
                '\n'
                '## The Drive\n'
                '`PurePosixPath` takes `C:/x` and `C:x` for relative paths, though on Windows they leave the folder. The drive is what\n'
                '`PureWindowsPath` reads before the first slash, so a path that has one is refused too.\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/IGNORED_FOLDERS.py': [
        (
            (
                'IGNORED_FOLDERS: Final[frozenset[str]] = frozenset({".git", ".venv", "venv", "__pycache__", "dist", "build", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules", "__DOC__"})\n'
                '"""The folders that are not part of the repository (a folder that ends with `.egg-info` is left out too)."""'
            ),
            (
                'IGNORED_FOLDERS: Final[frozenset[str]] = frozenset({".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules"})\n'
                '"""The folders that are not part of the repository, at any depth (a folder that ends with `.egg-info` is left out too)."""\n'
                '\n'
                '\n'
                '_DESIGN_NOTES = """\n'
                '# IGNORED_FOLDERS — Never Part of the Repository\n'
                '\n'
                '## Purpose\n'
                'The folders that git, the editor, the tests and the tools make by themselves. They are skipped wherever they are, because\n'
                'no library keeps its own code in a folder of such a name.\n'
                '\n'
                '## The Root Only\n'
                '`dist`, `build` and `__DOC__` are in `IGNORED_ROOT_FOLDERS`: a library may have a package of that name\n'
                '(`simplibs-build` has `src/simplibs/build/`).\n'
                '"""'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/_helpers/read_repository_texts.py': [
        (
            'from .IGNORED_FOLDERS import IGNORED_FOLDERS\n',
            (
                'from .IGNORED_FOLDERS import IGNORED_FOLDERS\n'
                'from .IGNORED_ROOT_FOLDERS import IGNORED_ROOT_FOLDERS\n'
            ),
        ),
        (
            '        subfolders[:] = sorted(name for name in subfolders if name not in IGNORED_FOLDERS and not name.endswith(".egg-info"))\n',
            (
                '        at_root = Path(folder) == root\n'
                '        subfolders[:] = sorted(\n'
                '            name for name in subfolders\n'
                '            if name not in IGNORED_FOLDERS\n'
                '            and not name.endswith(".egg-info")\n'
                '            and not (at_root and name in IGNORED_ROOT_FOLDERS)\n'
                '        )\n'
            ),
        ),
        (
            'the structure guide says are not part of the repository (`.git`, `.venv`, `dist`, …) are never entered.',
            (
                'the structure guide says are not part of the repository are never entered: `.git`, `.venv` and the caches at any\n'
                'depth, `dist`, `build` and `__DOC__` only in the root. A library named `simplibs-build` has a package `build` that is\n'
                'part of it, as `/build/` with a slash in `.gitignore` says.'
            ),
        ),
    ],
    'src/simplibs/guide/logic/names/derive_name_tokens.py': [
        (
            (
                '    name = folder_name[len(LIBRARY_PREFIX):]\n'
                '    if not (\n'
                '        folder_name.startswith(LIBRARY_PREFIX)\n'
            ),
            (
                '    is_text = isinstance(folder_name, str)\n'
                '    name = folder_name[len(LIBRARY_PREFIX):] if is_text else ""\n'
                '    if not (\n'
                '        is_text\n'
                '        and folder_name.startswith(LIBRARY_PREFIX)\n'
            ),
        ),
        (
            'GuideError: If the folder does not start with `simplibs-`,',
            'GuideError: If the folder name is not a text, does not start with `simplibs-`,',
        ),
        (
            '## Why a `dict`\n',
            (
                '## A Value That Is Not a Text\n'
                'It is the same mistake as a missing prefix: nothing in it starts with `simplibs-`. `is_text` keeps the `TypeError` of a\n'
                'slice away, and the error says what was given.\n'
                '\n'
                '## Why a `dict`\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/names/_validations/validate_library_folder_name.py': [
        (
            '    if not folder_name.startswith(LIBRARY_PREFIX):\n',
            '    if not isinstance(folder_name, str) or not folder_name.startswith(LIBRARY_PREFIX):\n',
        ),
        (
            'GuideError: If the prefix is missing,',
            'GuideError: If the value is not a text, the prefix is missing,',
        ),
        (
            'rules in the order a person would fix them: the prefix, the shape, the keyword. The first failure is raised.\n',
            (
                'rules in the order a person would fix them: the prefix, the shape, the keyword. The first failure is raised. A value\n'
                'that is not a text counts as a missing prefix.\n'
            ),
        ),
    ],
    'src/simplibs/guide/logic/check/check_no_todo_left.py': [
        (
            'Check that no a `TODO(simplibs)` is left',
            'Check that no `TODO(simplibs)` is left',
        ),
    ],
    'src/simplibs/guide/logic/check/check_no_tokens_left.py': [
        (
            'Check that no a token `@@NAME@@` is left',
            'Check that no token `@@NAME@@` is left',
        ),
    ],
    'src/simplibs/guide/logic/check/check_no_comments_left.py': [
        (
            (
                '## What Counts as a Placeholder\n'
                'Angle brackets with a word or words inside, without a slash, an attribute or a known HTML tag (`<br>`, `<details>`, …).\n'
                'A bare `<b>` is read as the HTML tag, not as a placeholder.\n'
            ),
            (
                '## What Counts as a Comment\n'
                'The start `<!--` of an HTML comment, wherever it stands in the two documents. The `<…>` placeholders are the business\n'
                'of `check_no_placeholders_left`.\n'
            ),
        ),
    ],
    'src/simplibs/guide/templates/MANIFEST.toml': [
        (
            'scripts/patch.py.tmpl',
            'scripts/apply.py.tmpl',
        ),
    ],
    'src/simplibs/guide/templates/scripts/create_files.py.tmpl': [
        (
            '        if relative_path.is_absolute() or ".." in relative_path.parts:\n',
            (
                '        # `anchor` is the drive and the root: `/x`, `C:/x` and `C:x` all leave the folder on Windows, where `is_absolute()` says no to two of them\n'
                '        if relative_path.anchor or ".." in relative_path.parts:\n'
            ),
        ),
    ],
    'src/simplibs/guide/templates/scripts/create_code_zip.py.tmpl': [
        (
            'EXCLUDED_FOLDERS = frozenset({".git", ".venv", "venv", "__DOC__", "__NEW__", "__pycache__", "dist", "build", ".idea", ".pytest_cache", "htmlcov"})\n',
            (
                'EXCLUDED_FOLDERS = frozenset({".git", ".venv", "venv", "__DOC__", "__NEW__", "__pycache__", ".idea", ".pytest_cache", "htmlcov"})\n'
                'EXCLUDED_ROOT_FOLDERS = frozenset({"dist", "build"})    # only in the root of the packed folder, like `/dist/` and `/build/` in `.gitignore`: a library may have a package of that name\n'
            ),
        ),
        (
            '"*.zip", ".coverage"',
            '"*.zip", "*.whl", ".coverage"',
        ),
        (
            (
                'def is_excluded_folder(name: str) -> bool:\n'
                '    return name in EXCLUDED_FOLDERS or any('
            ),
            (
                'def is_excluded_folder(name: str, in_root: bool) -> bool:\n'
                '    return name in EXCLUDED_FOLDERS or (in_root and name in EXCLUDED_ROOT_FOLDERS) or any('
            ),
        ),
        (
            'if not is_excluded_folder(name))',
            'if not is_excluded_folder(name, Path(current) == folder))',
        ),
    ],
    'src/simplibs/guide/templates/files/.gitignore.tmpl': [
        (
            (
                '# Build artifacts\n'
                'dist/\n'
                'build/\n'
                '*.egg-info/\n'
            ),
            (
                '# Build artifacts (`dist/` and `build/` only in the root: a library may have a package of that name)\n'
                '/dist/\n'
                '/build/\n'
                '*.egg-info/\n'
                '*.whl\n'
            ),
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
