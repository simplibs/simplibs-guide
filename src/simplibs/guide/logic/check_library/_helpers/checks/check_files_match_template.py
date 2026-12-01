from pathlib import Path
# Outers
from ...types import Finding
from .._commons import is_working_file, make_finding


def check_files_match_template(
    root: Path,
    expected: dict[str, bytes],
    kinds: dict[str, str],
) -> list[Finding]:
    """Check that the copies and the empty files are identical to their templates.

    Args:
        root: The folder of the library.
        expected: The path and the content of every file of the skeleton.
        kinds: The kind of every file (`copy`, `tokens`, `fill`, `empty`).

    Returns:
        A finding `file-differs` for each file of the kind `copy` or `empty` that exists and is not identical.
    """

    # 1. Only the files the author must not change; a missing file is the business of `check_files_exist`
    findings = []
    for target, content in expected.items():
        path = root / target
        if kinds[target] in ("copy", "empty") and not is_working_file(target) and path.is_file():
            if path.read_bytes() != content:
                findings.append(make_finding("file-differs", target, f"the file is not identical to its template (kind `{kinds[target]}`)"))

    return findings


_DESIGN_NOTES = """
# check_files_match_template — a Copy Stays a Copy

## Purpose
`.gitignore`, `.gitattributes`, `tests.yml` and the empty `py.typed` are the same in every library. The files that
the author fills in (`tokens`, `fill`) are not compared: they differ on purpose.
"""
