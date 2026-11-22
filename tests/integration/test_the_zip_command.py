import zipfile
from pathlib import Path

import pytest

from simplibs.guide.cli import run_cli


def _make_library(root: Path) -> Path:
    folder = root / "library"
    folder.mkdir()
    (folder / "a.txt").write_text("x", encoding="utf-8")
    (folder / ".git").mkdir()
    (folder / ".git" / "HEAD").write_text("x", encoding="utf-8")
    return folder


def test_zip_packs_a_folder_into_the_zip_named_by_the_option(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make_library(tmp_path)
    output = tmp_path / "out.zip"

    code = run_cli(["zip", str(folder), "-o", str(output)])

    assert code == 0
    assert zipfile.ZipFile(output).namelist() == ["a.txt"]
    assert capsys.readouterr().out == f"Packed 1 files (0 KB) into {output.resolve()}\n"


def test_zip_without_a_folder_packs_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make_library(tmp_path)
    monkeypatch.chdir(folder)

    code = run_cli(["zip"])

    assert code == 0
    assert (folder / "library.zip").is_file()
    assert zipfile.ZipFile(folder / "library.zip").namelist() == ["a.txt"]


def test_zip_with_the_dry_run_option_only_lists_the_files(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make_library(tmp_path)
    monkeypatch.chdir(folder)

    code = run_cli(["zip", "--dry-run"])

    assert code == 0
    assert not (folder / "library.zip").exists()
    assert capsys.readouterr().out.startswith("a.txt\n")


def test_zip_of_a_folder_that_does_not_exist_prints_the_error_and_returns_1(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code = run_cli(["zip", str(tmp_path / "nope")])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_ARCHIVE_FOLDER_MISSING_ERROR: ")


def test_zip_whose_output_is_a_folder_prints_the_error_and_returns_1(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make_library(tmp_path)

    code = run_cli(["zip", str(folder), "-o", str(tmp_path)])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR: ")


def test_the_help_of_zip_names_its_options(capsys: pytest.CaptureFixture[str]) -> None:
    code = run_cli(["zip", "--help"])

    output = capsys.readouterr().out
    assert code == 0
    assert "--output" in output
    assert "--dry-run" in output
