import os
import zipfile
from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.archive_library import archive_folder


def _make_files(root: Path, paths: list[str]) -> None:
    for path in paths:
        file = root / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text("x", encoding="utf-8")


def test_packs_the_files_of_the_folder_with_paths_that_start_in_the_folder(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt", "sub/b.txt"])
    output = tmp_path / "out.zip"

    report = archive_folder(folder, output=output)

    assert zipfile.ZipFile(output).namelist() == ["a.txt", "sub/b.txt"]
    assert report["files"] == ["a.txt", "sub/b.txt"]


def test_leaves_out_what_git_leaves_out(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(
        folder,
        [
            "keep.txt",
            "src/a.py",
            "src/__pycache__/a.pyc",
            "sub/htmlcov/b.bin",
            "build/out.bin",
            "dist/a.whl",
            "old.whl",
            "docs/readme.md",
            "__DOC__/_tools/t.py",
            ".mypy_cache/m.bin",
            ".git/HEAD",
            ".venv/lib/z.py",
            "demo.egg-info/PKG-INFO",
            "old.zip",
            ".env",
            ".coverage",
            "pkg/Thumbs.db",
            "_create_files.py",
            "library_batch.txt",
            "_old/a.py",
            "src/_old/b.py",
            "sub/_create_files.py",
            "sub/library_batch.txt",
        ],
    )

    report = archive_folder(folder, output=tmp_path / "out.zip")

    assert report["files"] == ["keep.txt", "docs/readme.md", "src/a.py", "sub/_create_files.py", "sub/library_batch.txt"]


def test_the_order_of_the_files_is_fixed(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["sub/z.txt", "b.txt", "sub/a.txt", "a.txt"])

    report = archive_folder(folder, output=tmp_path / "out.zip")

    assert report["files"] == ["a.txt", "b.txt", "sub/a.txt", "sub/z.txt"]


def test_a_package_called_build_or_dist_deeper_in_the_tree_is_packed(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["keep.txt", "build/out.bin", "dist/a.txt", "src/simplibs/demo/build/b.py", "src/simplibs/demo/dist/c.py"])

    report = archive_folder(folder, output=tmp_path / "out.zip")

    assert report["files"] == ["keep.txt", "src/simplibs/demo/build/b.py", "src/simplibs/demo/dist/c.py"]


def test_a_preview_lists_the_files_and_writes_nothing(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt"])
    output = tmp_path / "out.zip"

    report = archive_folder(folder, output=output, dry_run=True)

    assert report["files"] == ["a.txt"]
    assert report["written"] is False
    assert report["size_kb"] == 0
    assert not output.exists()


def test_the_report_says_what_was_written(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt"])
    output = tmp_path / "out.zip"

    report = archive_folder(folder, output=output)

    assert report == {
        "folder": str(folder.resolve()),
        "output": str(output.resolve()),
        "files": ["a.txt"],
        "written": True,
        "size_kb": 1,
    }


def test_a_zip_that_was_written_is_never_0_kb(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt"])

    assert archive_folder(folder, output=tmp_path / "out.zip")["size_kb"] == 1


def test_the_size_is_rounded_up_to_the_next_kilobyte(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    folder.mkdir()
    (folder / "a.bin").write_bytes(os.urandom(3000))
    output = tmp_path / "out.zip"

    size_kb = archive_folder(folder, output=output)["size_kb"]

    assert (size_kb - 1) * 1024 < output.stat().st_size <= size_kb * 1024


def test_the_zip_is_named_after_the_folder_and_put_in_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt"])
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)

    report = archive_folder(folder)

    assert report["output"] == str((elsewhere / "library.zip").resolve())
    assert (elsewhere / "library.zip").is_file()


def test_the_folders_above_the_zip_are_made(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt"])
    output = tmp_path / "new" / "deeper" / "out.zip"

    archive_folder(folder, output=output)

    assert output.is_file()


def test_a_zip_inside_the_folder_is_not_packed_into_itself(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt"])
    output = folder / "result.pack"

    archive_folder(folder, output=output)
    second = archive_folder(folder, output=output)

    assert second["files"] == ["a.txt"]
    assert zipfile.ZipFile(output).namelist() == ["a.txt"]


def test_a_zip_of_the_same_name_is_written_again(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    folder.mkdir()
    (folder / "a.txt").write_text("first", encoding="utf-8")
    output = tmp_path / "out.zip"
    archive_folder(folder, output=output)

    (folder / "a.txt").write_text("second", encoding="utf-8")
    archive_folder(folder, output=output)

    assert zipfile.ZipFile(output).read("a.txt") == b"second"


def test_an_empty_folder_gives_an_empty_zip(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    folder.mkdir()
    output = tmp_path / "out.zip"

    report = archive_folder(folder, output=output)

    assert report["files"] == []
    assert zipfile.ZipFile(output).namelist() == []


def test_a_folder_that_does_not_exist_is_refused_and_nothing_is_written(tmp_path: Path) -> None:
    output = tmp_path / "out.zip"

    with pytest.raises(GuideError) as info:
        archive_folder(tmp_path / "nope", output=output)

    assert info.value.error_name == "GUIDE_ARCHIVE_FOLDER_MISSING_ERROR"
    assert not output.exists()


def test_a_file_is_not_a_folder_to_pack(tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x", encoding="utf-8")

    with pytest.raises(GuideError) as info:
        archive_folder(file, output=tmp_path / "out.zip")

    assert info.value.error_name == "GUIDE_ARCHIVE_FOLDER_MISSING_ERROR"


def test_a_zip_whose_path_is_a_folder_is_refused(tmp_path: Path) -> None:
    folder = tmp_path / "library"
    _make_files(folder, ["a.txt"])
    target = tmp_path / "target"
    target.mkdir()

    with pytest.raises(GuideError) as info:
        archive_folder(folder, output=target)

    assert info.value.error_name == "GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR"
