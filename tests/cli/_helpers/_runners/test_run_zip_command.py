import argparse
import zipfile
from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.cli._helpers._runners import run_zip_command


def _make_library(root: Path) -> Path:
    folder = root / "library"
    folder.mkdir()
    (folder / "a.txt").write_text("x", encoding="utf-8")
    return folder


def test_packs_the_folder_into_the_zip_that_was_asked_for(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make_library(tmp_path)
    output = tmp_path / "out.zip"

    code = run_zip_command(argparse.Namespace(folder=str(folder), output=str(output), dry_run=False))

    assert code == 0
    assert zipfile.ZipFile(output).namelist() == ["a.txt"]
    assert capsys.readouterr().out == f"Packed 1 file (1 KB) into {output.resolve()}\n"


def test_without_an_output_the_zip_is_named_after_the_folder_in_the_current_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    folder = _make_library(tmp_path)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    monkeypatch.chdir(elsewhere)

    code = run_zip_command(argparse.Namespace(folder=str(folder), output=None, dry_run=False))

    assert code == 0
    assert (elsewhere / "library.zip").is_file()
    assert capsys.readouterr().out == f"Packed 1 file (1 KB) into {(elsewhere / 'library.zip').resolve()}\n"


def test_a_preview_prints_the_paths_and_writes_no_zip(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make_library(tmp_path)
    output = tmp_path / "out.zip"

    code = run_zip_command(argparse.Namespace(folder=str(folder), output=str(output), dry_run=True))

    assert code == 0
    assert not output.exists()
    assert capsys.readouterr().out == f"a.txt\n\nDry run: 1 file would be packed into {output.resolve()}\n"


def test_a_folder_that_does_not_exist_ends_in_the_error_of_the_library(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as info:
        run_zip_command(argparse.Namespace(folder=str(tmp_path / "nope"), output=None, dry_run=False))

    assert info.value.error_name == "GUIDE_ARCHIVE_FOLDER_MISSING_ERROR"
