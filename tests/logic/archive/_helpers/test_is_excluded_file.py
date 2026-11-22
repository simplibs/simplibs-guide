from pathlib import Path

import pytest

from simplibs.guide.logic.archive._helpers import is_excluded_file


@pytest.mark.parametrize(
    "relative",
    [
        "a.pyc",
        "sub/a.pyc",
        "a.pyo",
        "a.pyd",
        "x.zip",
        "sub/deeper/x.zip",
        "x.whl",
        "sub/deeper/x.whl",
        ".env",
        "sub/.env",
        ".coverage",
        ".coverage.host.123",
        ".DS_Store",
        "Thumbs.db",
        "pkg/Thumbs.db",
        "_create_files1.txt",
        "_create_files",
    ],
)
def test_these_files_are_left_out(relative: str) -> None:
    assert is_excluded_file(Path(relative)) is True


@pytest.mark.parametrize(
    "relative",
    ["a.py", "README.md", "sub/a.txt", "x.ZIP", "x.WHL", "x.whl.txt", ".env.example", ".coveragerc", "thumbs.db", "sub/_create_files1.txt", "pkg/_create_files"],
)
def test_these_files_are_packed(relative: str) -> None:
    assert is_excluded_file(Path(relative)) is False
