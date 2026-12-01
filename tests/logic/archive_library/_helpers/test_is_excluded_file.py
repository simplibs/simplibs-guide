from pathlib import Path

import pytest

from simplibs.guide.logic.archive_library._helpers import is_excluded_file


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
        # the six names of the tools and the mask of the batches they make, in the root
        "_create_files.py",
        "_create_files_test.txt",
        "_create_code_zip.py",
        "_fix_line_endings.py",
        "_create_batch.py",
        "_create_bare_batch.py",
        "library_batch.txt",
        "library_bare_batch.txt",
        "_create_files_batch.txt",
    ],
)
def test_these_files_are_left_out(relative: str) -> None:
    assert is_excluded_file(Path(relative)) is True


@pytest.mark.parametrize(
    "relative",
    ["a.py", "README.md", "sub/a.txt", "x.ZIP", "x.WHL", "x.whl.txt", ".env.example", ".coveragerc", "thumbs.db", "sub/_create_files1.txt", "pkg/_create_files",
        # the old mask `_create_files*` is gone: only the whole names and the mask of the batches count
        "_create_files1.txt", "_create_files", "_create_files_2.txt", "_create_files.py.bak", "_create_files_test.txt.bak",
        "_Create_files.py", "batch.txt", "x_batch.txt.bak",
        # the names and the mask of the root count only in the root
        "sub/_create_files.py", "sub/_create_files_test.txt", "sub/_create_code_zip.py", "sub/_fix_line_endings.py",
        "sub/_create_batch.py", "sub/_create_bare_batch.py", "pkg/library_batch.txt", "sub/_create_files_batch.txt",
    ],
)
def test_these_files_are_packed(relative: str) -> None:
    assert is_excluded_file(Path(relative)) is False
