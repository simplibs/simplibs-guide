import argparse
from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.cli._helpers._runners import run_create_batch_command


def _make(folder: Path, files: dict[str, str | bytes]) -> Path:
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return folder


def _arguments(folder: Path, output: Path | str | None = None, *, dry_run: bool = False, max_depth: int | None = None) -> argparse.Namespace:
    return argparse.Namespace(folder=str(folder), output=None if output is None else str(output), dry_run=dry_run, max_depth=max_depth)


def test_a_real_run_writes_the_batch_prints_what_was_packed_and_returns_0(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.md": "# H\n"})
    output = tmp_path / "out.txt"

    code = run_create_batch_command(_arguments(folder, output))

    assert code == 0
    assert output.read_bytes() == b"# >>> a.txt\nx\n\n# >>> sub/b.md\n# H\n"
    assert capsys.readouterr().out == f"Packed 2 files (1 KB) into {output.resolve()}\n"


def test_one_file_is_reported_as_one_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    output = tmp_path / "out.txt"

    run_create_batch_command(_arguments(folder, output))

    assert capsys.readouterr().out == f"Packed 1 file (1 KB) into {output.resolve()}\n"


def test_without_an_output_the_batch_is_named_after_the_folder_and_put_in_the_current_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    folder = _make(tmp_path / "work" / "mylib", {"a.txt": "x\n"})
    here = tmp_path / "here"
    here.mkdir()
    monkeypatch.chdir(here)

    code = run_create_batch_command(_arguments(folder))

    assert code == 0
    assert (here / "mylib_batch.txt").is_file()
    assert capsys.readouterr().out == f"Packed 1 file (1 KB) into {(here / 'mylib_batch.txt').resolve()}\n"


def test_the_folder_and_the_output_are_taken_from_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _make(tmp_path / "lib", {"a.txt": "x\n"})
    monkeypatch.chdir(tmp_path)

    run_create_batch_command(_arguments(Path("lib"), Path("rel") / "out.txt"))

    assert (tmp_path / "rel" / "out.txt").is_file()


def test_a_dot_is_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    monkeypatch.chdir(folder)

    run_create_batch_command(_arguments(Path("."), tmp_path / "out.txt"))

    assert (tmp_path / "out.txt").read_bytes() == b"# >>> a.txt\nx\n"
    capsys.readouterr()


def test_a_preview_lists_the_files_and_writes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.md": "# H\n"})
    output = tmp_path / "out.txt"

    code = run_create_batch_command(_arguments(folder, output, dry_run=True))

    assert code == 0
    assert not output.exists()
    assert capsys.readouterr().out == f"a.txt\nsub/b.md\n\nDry run: 2 files would be packed into {output.resolve()}\n"


def test_the_files_that_were_left_out_are_printed(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "c.bin": b"\x00"})
    output = tmp_path / "out.txt"

    run_create_batch_command(_arguments(folder, output))

    assert capsys.readouterr().out == f"Left out: c.bin (not UTF-8 text)\nPacked 1 file (1 KB) into {output.resolve()}, 1 left out\n"


@pytest.mark.parametrize(
    ("max_depth", "expected"),
    [
        pytest.param(0, "Packed 1 file", id="0-is-the-files-of-the-folder-itself-and-not-no-limit"),
        pytest.param(1, "Packed 2 files", id="1-is-one-level-below"),
        pytest.param(None, "Packed 3 files", id="no-limit"),
    ],
)
def test_the_depth_is_passed_on(tmp_path: Path, capsys: pytest.CaptureFixture[str], max_depth: int | None, expected: str) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "a\n", "l1/b.txt": "b\n", "l1/l2/c.txt": "c\n"})

    run_create_batch_command(_arguments(folder, tmp_path / "out.txt", max_depth=max_depth))

    assert capsys.readouterr().out.startswith(expected)


def test_a_folder_that_does_not_exist_gives_the_error_of_the_library_and_prints_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(GuideError) as caught:
        run_create_batch_command(_arguments(tmp_path / "nowhere", tmp_path / "out.txt"))

    assert caught.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"
    assert capsys.readouterr().out == ""


def test_a_folder_with_nothing_to_pack_gives_the_error_of_the_library(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.bin": b"\x00"})

    with pytest.raises(GuideError) as caught:
        run_create_batch_command(_arguments(folder, tmp_path / "out.txt"))

    assert caught.value.error_name == "GUIDE_BATCH_NOTHING_TO_PACK_ERROR"


def test_a_negative_depth_gives_the_error_of_the_library(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    with pytest.raises(GuideError) as caught:
        run_create_batch_command(_arguments(folder, tmp_path / "out.txt", max_depth=-1))

    assert caught.value.error_name == "GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR"


def test_an_output_that_is_a_folder_gives_the_error_of_the_library(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    with pytest.raises(GuideError) as caught:
        run_create_batch_command(_arguments(folder, tmp_path))

    assert caught.value.error_name == "GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR"
