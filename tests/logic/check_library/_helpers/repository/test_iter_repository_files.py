from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.logic.check_library._helpers.repository import iter_repository_files


def _make(root: Path, *paths: str) -> None:
    for path in paths:
        target = root / path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(b"x")


def test_every_file_is_listed_under_its_path_written_with_a_slash(tmp_path: Path) -> None:
    _make(tmp_path, "README.md", "src/simplibs/a/__init__.py")

    assert iter_repository_files(tmp_path) == ["README.md", "src/simplibs/a/__init__.py"]


def test_a_file_that_is_not_text_is_listed_too(tmp_path: Path) -> None:
    (tmp_path / "logo.png").write_bytes(b"\xff\xfe\x00\x01")
    (tmp_path / "a.md").write_text("a", encoding="utf-8")

    assert iter_repository_files(tmp_path) == ["a.md", "logo.png"]


def test_the_files_of_a_folder_come_sorted_and_the_folders_sorted_after_them(tmp_path: Path) -> None:
    _make(tmp_path, "z.md", "a.md", "docs/m.md", "b/x.md", "docs/a.md")

    assert iter_repository_files(tmp_path) == ["a.md", "z.md", "b/x.md", "docs/a.md", "docs/m.md"]


def test_an_empty_folder_gives_nothing(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()

    assert iter_repository_files(tmp_path) == []


def test_the_files_that_begin_with_a_dot_are_listed(tmp_path: Path) -> None:
    _make(tmp_path, ".gitignore", ".github/workflows/tests.yml")

    assert iter_repository_files(tmp_path) == [".gitignore", ".github/workflows/tests.yml"]


@pytest.mark.parametrize("folder", [".git", ".venv", "venv", "_old", ".idea", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules"])
def test_a_folder_that_is_never_part_of_the_repository_is_not_entered_at_any_depth(tmp_path: Path, folder: str) -> None:
    _make(tmp_path, f"{folder}/x.txt", f"src/{folder}/y.txt", "a.md")

    assert iter_repository_files(tmp_path) == ["a.md"]


@pytest.mark.parametrize("folder", ["_old2", "old", "_Old"])
def test_a_folder_that_only_looks_like_the_backup_folder_is_part_of_the_library(tmp_path: Path, folder: str) -> None:
    _make(tmp_path, f"src/{folder}/y.txt")

    assert iter_repository_files(tmp_path) == [f"src/{folder}/y.txt"]


def test_a_folder_that_ends_with_egg_info_is_not_entered(tmp_path: Path) -> None:
    _make(tmp_path, "simplibs_a.egg-info/PKG-INFO", "src/x.egg-info/PKG-INFO", "a.md")

    assert iter_repository_files(tmp_path) == ["a.md"]


@pytest.mark.parametrize("folder", ["dist", "build", "__DOC__"])
def test_the_folders_of_the_root_that_a_build_or_the_author_leaves_are_not_entered(tmp_path: Path, folder: str) -> None:
    _make(tmp_path, f"{folder}/x.txt", "a.md")

    assert iter_repository_files(tmp_path) == ["a.md"]


@pytest.mark.parametrize("folder", ["dist", "build", "__DOC__"])
def test_but_a_folder_of_that_name_deeper_in_the_tree_is_part_of_the_library(tmp_path: Path, folder: str) -> None:
    _make(tmp_path, f"src/simplibs/{folder}/x.py")

    assert iter_repository_files(tmp_path) == [f"src/simplibs/{folder}/x.py"]


@pytest.mark.parametrize(
    "name",
    [
        "_create_files.py",
        "_create_files_batch.txt",
        "_create_files_test.txt",
        "_create_code_zip.py",
        "_fix_line_endings.py",
        "_create_batch.py",
        "_create_bare_batch.py",
        "library_batch.txt",
        "library_bare_batch.txt",
    ],
)
def test_the_working_files_of_the_root_are_left_out(tmp_path: Path, name: str) -> None:
    _make(tmp_path, name, "a.md")

    assert iter_repository_files(tmp_path) == ["a.md"]


def test_a_file_with_the_name_of_a_working_file_below_the_root_is_listed(tmp_path: Path) -> None:
    _make(tmp_path, "tests/_create_files_test.py")

    assert iter_repository_files(tmp_path) == ["tests/_create_files_test.py"]


@pytest.mark.parametrize("path", ["src/_create_files.py", "docs/_create_files_test.txt", "docs/library_batch.txt", "tools/_create_batch.py"])
def test_the_names_and_the_mask_of_the_tools_below_the_root_are_listed(tmp_path: Path, path: str) -> None:
    _make(tmp_path, path)

    assert iter_repository_files(tmp_path) == [path]


@pytest.mark.parametrize("name", ["_create_files_2.txt", "_create_files", "_create_files.py.bak", "library_batch.txt.bak"])
def test_a_file_that_only_looks_like_a_working_file_of_the_root_is_listed(tmp_path: Path, name: str) -> None:
    _make(tmp_path, name)

    assert iter_repository_files(tmp_path) == [name]


def test_a_relative_root_works_and_the_folders_of_the_root_are_still_left_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _make(tmp_path, "dist/x.txt", "a.md")
    monkeypatch.chdir(tmp_path)

    assert iter_repository_files(Path(".")) == ["a.md"]


def test_a_link_to_a_file_that_does_not_exist_is_not_listed(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    symlink_or_skip(tmp_path / "gone.md", tmp_path / "nowhere.md")
    _make(tmp_path, "a.md")

    assert iter_repository_files(tmp_path) == ["a.md"]


def test_a_link_to_a_file_is_listed_as_that_file(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    _make(tmp_path, "a.md")
    symlink_or_skip(tmp_path / "b.md", tmp_path / "a.md")

    assert iter_repository_files(tmp_path) == ["a.md", "b.md"]


def test_a_link_to_a_folder_is_not_entered(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    _make(tmp_path, "real/x.md")
    symlink_or_skip(tmp_path / "alias", tmp_path / "real", directory=True)

    assert iter_repository_files(tmp_path) == ["real/x.md"]


def test_the_folder_is_not_changed(tmp_path: Path) -> None:
    _make(tmp_path, "a.md", "docs/b.md")

    iter_repository_files(tmp_path)

    assert sorted(path.relative_to(tmp_path).as_posix() for path in tmp_path.rglob("*")) == ["a.md", "docs", "docs/b.md"]
