from pathlib import Path

import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_files_exist import check_files_exist


EXPECTED = {"README.md": b"r", "src/simplibs/demo/__init__.py": b"", "docs/guide.md": b"g"}


def write(root: Path, *paths: str) -> None:
    for relative in paths:
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(b"x")


def test_every_file_of_the_skeleton_is_there_and_nothing_is_found(tmp_path: Path) -> None:
    write(tmp_path, *EXPECTED)

    assert check_files_exist(tmp_path, EXPECTED) == []


def test_a_file_that_is_not_there_is_a_finding(tmp_path: Path) -> None:
    write(tmp_path, "README.md", "docs/guide.md")

    assert check_files_exist(tmp_path, EXPECTED) == [
        {
            "id": "missing-file:src/simplibs/demo/__init__.py",
            "check": "missing-file",
            "path": "src/simplibs/demo/__init__.py",
            "message": "the file of the skeleton does not exist",
        }
    ]


def test_every_missing_file_has_its_own_finding_in_the_order_of_the_skeleton(tmp_path: Path) -> None:
    assert [finding["path"] for finding in check_files_exist(tmp_path, EXPECTED)] == ["README.md", "src/simplibs/demo/__init__.py", "docs/guide.md"]


def test_a_folder_in_the_place_of_a_file_counts_as_missing(tmp_path: Path) -> None:
    (tmp_path / "README.md").mkdir()
    write(tmp_path, "src/simplibs/demo/__init__.py", "docs/guide.md")

    assert [finding["path"] for finding in check_files_exist(tmp_path, EXPECTED)] == ["README.md"]


def test_the_content_of_the_files_is_not_looked_at(tmp_path: Path) -> None:
    write(tmp_path, *EXPECTED)

    assert check_files_exist(tmp_path, {"README.md": b"completely different"}) == []


@pytest.mark.parametrize(
    "target",
    [
        "_create_files.py", "_create_files_batch.txt", "_create_files_test.txt", "_create_code_zip.py", "_fix_line_endings.py", "_create_batch.py", "_create_bare_batch.py",
        "library_batch.txt", "library_bare_batch.txt",
        "__DOC__/_tools/_create_files.py", "__DOC__/_tools/_create_files_batch.txt", "__DOC__/_tools/_create_code_zip.py",
        "__DOC__/_tools/_fix_line_endings.py", "__DOC__/_tools/_create_batch.py", "__DOC__/_tools/_create_bare_batch.py",
    ],
)
def test_a_working_file_is_not_required(tmp_path: Path, target: str) -> None:
    assert check_files_exist(tmp_path, {target: b"x"}) == []


@pytest.mark.parametrize("target", ["src/_create_files.py", "docs/library_batch.txt", "_create_files_2.txt", "_create_files.py.bak"])
def test_a_file_that_only_looks_like_a_working_file_is_required(tmp_path: Path, target: str) -> None:
    assert [finding["path"] for finding in check_files_exist(tmp_path, {target: b"x"})] == [target]


def test_a_skeleton_without_files_needs_nothing(tmp_path: Path) -> None:
    assert check_files_exist(tmp_path, {}) == []


def test_a_folder_that_does_not_exist_lacks_every_file(tmp_path: Path) -> None:
    assert len(check_files_exist(tmp_path / "nowhere", EXPECTED)) == 3
