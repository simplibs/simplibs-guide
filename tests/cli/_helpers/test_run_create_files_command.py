import argparse
from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.cli._helpers import run_create_files_command

BATCH = "# >>> src/a.py\nprint(1)\n\n# >>> docs/n.md\ntext\n"


def _arguments(folder: Path, *, batch: Path | str | None = None, only: list[str] | None = None, dry_run: bool = False) -> argparse.Namespace:
    return argparse.Namespace(batch=None if batch is None else str(batch), folder=str(folder), only=only, dry_run=dry_run)


def _make_batch(path: Path, text: str = BATCH) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def test_without_a_batch_the_file_in_the_folder_is_made_and_reported(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _make_batch(tmp_path / "_create_files_batch.txt")

    code = run_create_files_command(_arguments(tmp_path))

    assert code == 0
    assert (tmp_path / "src" / "a.py").read_bytes() == b"print(1)\n"
    assert capsys.readouterr().out == "Created: src/a.py\nCreated: docs/n.md\n\nFinished: 2 files processed.\n"


def test_a_named_batch_is_used_and_the_files_go_to_the_folder(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    batch = _make_batch(tmp_path / "elsewhere" / "b.txt")

    code = run_create_files_command(_arguments(tmp_path / "lib", batch=batch))

    assert code == 0
    assert (tmp_path / "lib" / "docs" / "n.md").read_bytes() == b"text\n"
    assert capsys.readouterr().out.startswith("Created: src/a.py\n")


def test_relative_paths_are_taken_from_the_folder_the_command_runs_in(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _make_batch(tmp_path / "b.txt")
    monkeypatch.chdir(tmp_path)

    code = run_create_files_command(_arguments(Path("out"), batch="b.txt"))

    assert code == 0
    assert (tmp_path / "out" / "src" / "a.py").is_file()


def test_a_second_run_says_that_the_files_were_overwritten(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _make_batch(tmp_path / "_create_files_batch.txt")
    run_create_files_command(_arguments(tmp_path))
    capsys.readouterr()

    code = run_create_files_command(_arguments(tmp_path))

    assert code == 0
    assert capsys.readouterr().out == "Overwritten: src/a.py\nOverwritten: docs/n.md\n\nFinished: 2 files processed.\n"


def test_a_preview_prints_what_would_happen_and_writes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _make_batch(tmp_path / "_create_files_batch.txt")

    code = run_create_files_command(_arguments(tmp_path, dry_run=True))

    assert code == 0
    assert not (tmp_path / "src").exists()
    assert capsys.readouterr().out == "Would create: src/a.py\nWould create: docs/n.md\n\nDry run, nothing written: 2 files planned.\n"


def test_the_first_folders_that_are_allowed_are_passed_on(tmp_path: Path) -> None:
    _make_batch(tmp_path / "_create_files_batch.txt")

    code = run_create_files_command(_arguments(tmp_path, only=["src", "docs"]))

    assert code == 0
    assert (tmp_path / "docs" / "n.md").is_file()


def test_a_path_outside_the_allowed_folders_ends_in_the_error_of_the_library_and_nothing_is_written(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _make_batch(tmp_path / "_create_files_batch.txt")

    with pytest.raises(GuideError) as caught:
        run_create_files_command(_arguments(tmp_path, only=["src"]))

    assert caught.value.error_name == "GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR"
    assert not (tmp_path / "src").exists()
    assert capsys.readouterr().out == ""


@pytest.mark.parametrize("only", [None, []])
def test_no_list_of_folders_allows_any_folder(tmp_path: Path, only: list[str] | None) -> None:
    _make_batch(tmp_path / "_create_files_batch.txt")

    assert run_create_files_command(_arguments(tmp_path, only=only)) == 0


def test_a_batch_that_does_not_exist_ends_in_the_error_of_the_library(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(GuideError) as caught:
        run_create_files_command(_arguments(tmp_path))

    assert caught.value.error_name == "GUIDE_BATCH_MISSING_ERROR"
    assert capsys.readouterr().out == ""
