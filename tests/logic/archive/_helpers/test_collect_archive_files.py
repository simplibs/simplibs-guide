from pathlib import Path

import pytest

from simplibs.guide.logic.archive._helpers import collect_archive_files


def _make_files(root: Path, paths: list[str]) -> None:
    for path in paths:
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("x", encoding="utf-8")


def test_the_files_are_relative_paths_in_a_fixed_order(tmp_path: Path) -> None:
    _make_files(tmp_path, ["sub/z.txt", "b.txt", "sub/a.txt", "a.txt", "sub/deeper/c.txt"])

    assert collect_archive_files(tmp_path) == [
        Path("a.txt"),
        Path("b.txt"),
        Path("sub/a.txt"),
        Path("sub/z.txt"),
        Path("sub/deeper/c.txt"),
    ]


def test_a_folder_that_is_left_out_is_not_entered_at_any_depth(tmp_path: Path) -> None:
    _make_files(tmp_path, ["keep.txt", ".git/HEAD", ".venv/lib/a.py", "sub/htmlcov/b.bin", "sub/__pycache__/c.pyc", "x.egg-info/PKG-INFO"])

    assert collect_archive_files(tmp_path) == [Path("keep.txt")]


def test_a_file_that_is_left_out_is_not_listed(tmp_path: Path) -> None:
    _make_files(
        tmp_path,
        ["a.py", "a.pyc", "sub/old.zip", "_create_files.py", "library_batch.txt", "sub/_create_files.py", "sub/library_batch.txt"],
    )

    # the names and the mask of the tools count only in the root
    assert collect_archive_files(tmp_path) == [Path("a.py"), Path("sub/_create_files.py"), Path("sub/library_batch.txt")]


def test_an_empty_folder_has_no_files(tmp_path: Path) -> None:
    assert collect_archive_files(tmp_path) == []


def test_dist_and_build_are_left_out_in_the_root_only(tmp_path: Path) -> None:
    _make_files(tmp_path, ["keep.txt", "dist/a.txt", "build/b.txt", "src/build/c.py", "pkg/dist/d.py", "pkg/dist/deep/e.py"])

    assert collect_archive_files(tmp_path) == [
        Path("keep.txt"),
        Path("pkg/dist/d.py"),
        Path("pkg/dist/deep/e.py"),
        Path("src/build/c.py"),
    ]


def test_the_packed_folder_is_the_root_whatever_its_own_name_is(tmp_path: Path) -> None:
    folder = tmp_path / "dist"
    _make_files(folder, ["a.txt", "build/b.txt", "src/c.py"])

    assert collect_archive_files(folder) == [Path("a.txt"), Path("src/c.py")]


def test_a_relative_folder_finds_its_root_as_well(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _make_files(tmp_path / "lib", ["a.txt", "build/b.txt", "src/build/c.py"])
    monkeypatch.chdir(tmp_path)

    assert collect_archive_files(Path("lib")) == [Path("a.txt"), Path("src/build/c.py")]


def test_a_wheel_is_not_packed_at_any_depth(tmp_path: Path) -> None:
    _make_files(tmp_path, ["keep.txt", "a.whl", "sub/b.whl", "dist/c.whl"])

    assert collect_archive_files(tmp_path) == [Path("keep.txt")]


def test_the_doc_folder_is_left_out_in_the_root_only(tmp_path: Path) -> None:
    _make_files(tmp_path, ["keep.txt", "__DOC__/_tools/t.py", "src/__DOC__/d.py"])

    assert collect_archive_files(tmp_path) == [Path("keep.txt"), Path("src/__DOC__/d.py")]


def test_the_backup_folder_is_left_out_at_any_depth_by_its_exact_name(tmp_path: Path) -> None:
    _make_files(tmp_path, ["keep.txt", "_old/a.py", "src/_old/b.py", "src/_old/deeper/c.py", "src/_old2/d.py"])

    assert collect_archive_files(tmp_path) == [Path("keep.txt"), Path("src/_old2/d.py")]
