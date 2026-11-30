from pathlib import Path

import pytest

from simplibs.guide.cli import run_cli

BATCH = "# >>> src/a.py\nprint(1)\n\n# >>> docs/n.md\ntext\n"


def _make_batch(path: Path, text: str = BATCH) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))
    return path


def test_create_files_makes_the_files_in_the_folder_of_the_option_and_takes_the_batch_from_where_it_runs(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    folder = tmp_path / "lib"
    _make_batch(tmp_path / "b.txt")
    _make_batch(folder / "b.txt", "# >>> decoy.txt\nd\n")  # the batch of the same name in the folder of the option is not the one
    monkeypatch.chdir(tmp_path)

    code = run_cli(["create-files", "b.txt", "-C", str(folder)])

    assert code == 0
    assert (folder / "src" / "a.py").read_bytes() == b"print(1)\n"
    assert not (folder / "decoy.txt").exists()
    assert capsys.readouterr().out == "Created: src/a.py\nCreated: docs/n.md\n\nFinished: 2 files processed.\n"


def test_create_files_works_in_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _make_batch(tmp_path / "b.txt")
    monkeypatch.chdir(tmp_path)

    code = run_cli(["create-files", "b.txt"])

    assert code == 0
    assert (tmp_path / "docs" / "n.md").is_file()


def test_create_files_with_a_named_batch_and_a_folder(tmp_path: Path) -> None:
    batch = _make_batch(tmp_path / "work" / "my_batch.txt")

    code = run_cli(["create-files", str(batch), "--folder", str(tmp_path / "lib")])

    assert code == 0
    assert (tmp_path / "lib" / "src" / "a.py").is_file()


def test_create_files_with_the_dry_run_option_only_lists_the_files(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    batch = _make_batch(tmp_path / "b.txt")

    code = run_cli(["create-files", str(batch), "-C", str(tmp_path), "--dry-run"])

    assert code == 0
    assert not (tmp_path / "src").exists()
    assert capsys.readouterr().out == "Would create: src/a.py\nWould create: docs/n.md\n\nDry run, nothing written: 2 files planned.\n"


def test_create_files_says_what_it_overwrote(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    batch = _make_batch(tmp_path / "b.txt")
    run_cli(["create-files", str(batch), "-C", str(tmp_path)])
    capsys.readouterr()

    code = run_cli(["create-files", str(batch), "-C", str(tmp_path)])

    assert code == 0
    assert capsys.readouterr().out.startswith("Overwritten: src/a.py\nOverwritten: docs/n.md\n")


def test_create_files_with_only_makes_the_files_of_the_allowed_folders(tmp_path: Path) -> None:
    batch = _make_batch(tmp_path / "b.txt")

    code = run_cli(["create-files", str(batch), "-C", str(tmp_path), "--only", "src", "--only", "docs"])

    assert code == 0
    assert (tmp_path / "docs" / "n.md").is_file()


def test_create_files_with_only_refuses_a_path_outside_and_writes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    batch = _make_batch(tmp_path / "b.txt")

    code = run_cli(["create-files", str(batch), "-C", str(tmp_path), "--only", "src"])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR: ")
    assert not (tmp_path / "src").exists()


def test_create_files_without_a_batch_is_refused_by_the_parser_and_returns_2(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code = run_cli(["create-files", "-C", str(tmp_path)])

    assert code == 2
    assert "required: batch" in capsys.readouterr().err


def test_create_files_with_a_batch_that_does_not_exist_prints_the_error_and_returns_1(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    code = run_cli(["create-files", str(tmp_path / "nope.txt"), "-C", str(tmp_path)])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_MISSING_ERROR: ")


def test_create_files_with_a_path_that_leaves_the_folder_writes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = tmp_path / "lib"
    batch = _make_batch(tmp_path / "b.txt", "# >>> good.txt\nx\n# >>> ../bad.txt\ny\n")

    code = run_cli(["create-files", str(batch), "-C", str(folder)])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_PATH_INVALID_ERROR: ")
    assert not folder.exists()
    assert not (tmp_path / "bad.txt").exists()


def test_create_files_with_a_text_that_has_no_marker_prints_the_error_and_returns_1(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    batch = _make_batch(tmp_path / "b.txt", "just a text\n")

    code = run_cli(["create-files", str(batch), "-C", str(tmp_path)])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_EMPTY_ERROR: ")


def test_the_help_of_create_files_names_its_options(capsys: pytest.CaptureFixture[str]) -> None:
    code = run_cli(["create-files", "--help"])

    output = capsys.readouterr().out
    assert code == 0
    assert "--folder" in output
    assert "--only" in output
    assert "--dry-run" in output


def test_a_file_made_by_the_command_lands_in_a_library_made_by_new(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = tmp_path / "simplibs-demo-lib"
    assert run_cli(["new", str(folder), "--yes"]) == 0
    batch = _make_batch(tmp_path / "b.txt", "# >>> tests/test_demo.py\ndef test_it() -> None:\n    assert True\n")
    capsys.readouterr()

    code = run_cli(["create-files", str(batch), "-C", str(folder), "--only", "tests"])

    assert code == 0
    assert (folder / "tests" / "test_demo.py").read_bytes() == b"def test_it() -> None:\n    assert True\n"
    assert capsys.readouterr().out == "Created: tests/test_demo.py\n\nFinished: 1 file processed.\n"


def test_create_files_reads_a_batch_that_an_editor_saved_with_a_bom(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    batch = tmp_path / "b.txt"
    batch.write_bytes(b"\xef\xbb\xbf" + BATCH.encode("utf-8"))

    code = run_cli(["create-files", str(batch), "-C", str(tmp_path / "lib")])

    assert code == 0
    assert (tmp_path / "lib" / "src" / "a.py").is_file()
    assert capsys.readouterr().out == "Created: src/a.py\nCreated: docs/n.md\n\nFinished: 2 files processed.\n"
