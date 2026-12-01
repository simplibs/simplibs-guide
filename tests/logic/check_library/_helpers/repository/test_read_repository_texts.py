from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.logic.check_library._helpers.repository import read_repository_texts


def write_tree(root: Path, files: dict[str, str | bytes]) -> None:
    for relative, content in files.items():
        path = root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))


def test_the_text_of_every_file_is_read_under_its_path_written_with_a_slash(tmp_path: Path) -> None:
    write_tree(tmp_path, {"README.md": "readme", "src/simplibs/demo/__init__.py": "init", "docs/a/b.md": "deep"})

    assert read_repository_texts(tmp_path) == {
        "README.md": "readme",
        "src/simplibs/demo/__init__.py": "init",
        "docs/a/b.md": "deep",
    }


def test_the_files_of_a_folder_come_sorted_and_the_folders_sorted_after_them(tmp_path: Path) -> None:
    write_tree(tmp_path, {"b.txt": "", "a.txt": "", "z/1.txt": "", "m/2.txt": "", "m/1.txt": ""})

    assert list(read_repository_texts(tmp_path)) == ["a.txt", "b.txt", "m/1.txt", "m/2.txt", "z/1.txt"]


def test_an_empty_folder_gives_nothing(tmp_path: Path) -> None:
    assert read_repository_texts(tmp_path) == {}


def test_a_file_that_is_empty_is_read_as_an_empty_text(tmp_path: Path) -> None:
    write_tree(tmp_path, {"empty.txt": ""})

    assert read_repository_texts(tmp_path) == {"empty.txt": ""}


def test_the_files_that_begin_with_a_dot_are_read(tmp_path: Path) -> None:
    write_tree(tmp_path, {".gitignore": "x", ".github/workflows/tests.yml": "y"})

    assert read_repository_texts(tmp_path) == {".gitignore": "x", ".github/workflows/tests.yml": "y"}


def test_the_line_ends_are_kept_as_they_are_in_the_file(tmp_path: Path) -> None:
    write_tree(tmp_path, {"a.txt": b"a\r\nb\nc\r", "b.txt": b"x\n"})

    assert read_repository_texts(tmp_path) == {"a.txt": "a\r\nb\nc\r", "b.txt": "x\n"}


def test_letters_outside_ascii_are_read_as_utf8_and_a_byte_order_mark_stays(tmp_path: Path) -> None:
    write_tree(tmp_path, {"a.txt": "příliš žluťoučký", "b.txt": b"\xef\xbb\xbfbom"})

    assert read_repository_texts(tmp_path) == {"a.txt": "příliš žluťoučký", "b.txt": "\ufeffbom"}


def test_a_file_that_is_not_utf8_text_is_left_out(tmp_path: Path) -> None:
    write_tree(tmp_path, {"image.png": b"\x89PNG\r\n\x1a\n\xff\xfe\x00", "text.txt": "text", "broken.txt": b"ok \xff ok"})

    assert read_repository_texts(tmp_path) == {"text.txt": "text"}


@pytest.mark.parametrize("folder", [".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules"])
def test_a_folder_that_is_never_part_of_the_repository_is_not_entered_at_the_root(tmp_path: Path, folder: str) -> None:
    write_tree(tmp_path, {f"{folder}/inside.txt": "x", f"{folder}/deeper/inside.txt": "x", "kept.txt": "k"})

    assert read_repository_texts(tmp_path) == {"kept.txt": "k"}


@pytest.mark.parametrize("folder", [".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules"])
def test_and_not_entered_deeper_in_the_tree_either(tmp_path: Path, folder: str) -> None:
    write_tree(tmp_path, {f"src/{folder}/inside.txt": "x", "src/kept.txt": "k"})

    assert read_repository_texts(tmp_path) == {"src/kept.txt": "k"}


def test_a_folder_that_ends_with_egg_info_is_not_entered_at_any_depth(tmp_path: Path) -> None:
    write_tree(tmp_path, {"simplibs_demo.egg-info/PKG-INFO": "x", "src/simplibs_demo.egg-info/PKG-INFO": "x", "src/kept.txt": "k"})

    assert read_repository_texts(tmp_path) == {"src/kept.txt": "k"}


@pytest.mark.parametrize("folder", ["dist", "build", "__DOC__"])
def test_the_folders_of_the_root_that_a_build_or_the_author_leaves_are_not_entered(tmp_path: Path, folder: str) -> None:
    write_tree(tmp_path, {f"{folder}/inside.txt": "x", f"{folder}/deeper/inside.txt": "x", "kept.txt": "k"})

    assert read_repository_texts(tmp_path) == {"kept.txt": "k"}


@pytest.mark.parametrize("folder", ["dist", "build", "__DOC__"])
def test_but_a_folder_of_that_name_deeper_in_the_tree_is_part_of_the_library(tmp_path: Path, folder: str) -> None:
    write_tree(tmp_path, {f"src/simplibs/{folder}/module.py": "code", f"{folder}/inside.txt": "x"})

    assert read_repository_texts(tmp_path) == {f"src/simplibs/{folder}/module.py": "code"}


def test_a_file_named_like_a_folder_of_the_root_is_read(tmp_path: Path) -> None:
    write_tree(tmp_path, {"build": "a file", "dist": "a file"})

    assert read_repository_texts(tmp_path) == {"build": "a file", "dist": "a file"}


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
    ],
)
def test_the_working_files_of_the_root_are_left_out(tmp_path: Path, name: str) -> None:
    write_tree(tmp_path, {name: "work", "kept.txt": "k"})

    assert read_repository_texts(tmp_path) == {"kept.txt": "k"}


def test_a_numbered_batch_of_the_old_kind_is_a_file_of_the_repository_now(tmp_path: Path) -> None:
    write_tree(tmp_path, {"_create_files_3.txt": "text"})

    assert read_repository_texts(tmp_path) == {"_create_files_3.txt": "text"}


def test_a_file_with_the_name_of_a_working_file_below_the_root_is_read(tmp_path: Path) -> None:
    write_tree(tmp_path, {"src/_create_files.py": "code"})

    assert read_repository_texts(tmp_path) == {"src/_create_files.py": "code"}


def test_a_relative_root_works_and_the_folders_of_the_root_are_still_left_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    write_tree(tmp_path, {"build/x.txt": "x", "src/build/y.txt": "y", "kept.txt": "k"})
    monkeypatch.chdir(tmp_path)

    assert read_repository_texts(Path(".")) == {"kept.txt": "k", "src/build/y.txt": "y"}


def test_a_file_that_the_system_does_not_let_be_read_is_left_out(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    write_tree(tmp_path, {"locked.txt": "secret", "open.txt": "open"})
    original = Path.read_bytes

    def refuse_the_locked_one(self: Path) -> bytes:
        if self.name == "locked.txt":
            raise PermissionError(13, "Permission denied", str(self))
        return original(self)

    monkeypatch.setattr(Path, "read_bytes", refuse_the_locked_one)

    assert read_repository_texts(tmp_path) == {"open.txt": "open"}


@pytest.mark.revocable_permissions
def test_a_file_without_the_right_to_read_it_is_left_out(tmp_path: Path) -> None:
    write_tree(tmp_path, {"locked.txt": "secret", "open.txt": "open"})
    (tmp_path / "locked.txt").chmod(0o000)

    try:
        result = read_repository_texts(tmp_path)
    finally:
        (tmp_path / "locked.txt").chmod(0o600)

    assert result == {"open.txt": "open"}


def test_a_link_to_a_file_that_does_not_exist_is_left_out(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    write_tree(tmp_path, {"open.txt": "open"})
    symlink_or_skip(tmp_path / "dangling.txt", tmp_path / "nowhere.txt")

    assert read_repository_texts(tmp_path) == {"open.txt": "open"}


def test_a_link_to_a_file_is_read_as_that_file(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    write_tree(tmp_path, {"real.txt": "content"})
    symlink_or_skip(tmp_path / "link.txt", tmp_path / "real.txt")

    assert read_repository_texts(tmp_path) == {"link.txt": "content", "real.txt": "content"}


def test_a_link_to_a_folder_is_not_entered(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    write_tree(tmp_path / "real", {"inside.txt": "x"})
    symlink_or_skip(tmp_path / "link", tmp_path / "real", directory=True)

    assert read_repository_texts(tmp_path) == {"real/inside.txt": "x"}


def test_nothing_in_the_folder_is_changed(tmp_path: Path) -> None:
    write_tree(tmp_path, {"a.txt": "a", "b/c.txt": "c"})
    before = sorted(path.relative_to(tmp_path).as_posix() for path in tmp_path.rglob("*"))

    read_repository_texts(tmp_path)

    assert sorted(path.relative_to(tmp_path).as_posix() for path in tmp_path.rglob("*")) == before
