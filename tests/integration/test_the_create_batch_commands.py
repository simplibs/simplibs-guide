from pathlib import Path

import pytest

from simplibs.guide.cli import run_cli

COMMANDS = ["create-batch", "create-bare-batch"]


def _make(folder: Path, files: dict[str, str | bytes]) -> Path:
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return folder


def _read_tree(folder: Path) -> dict[str, bytes]:
    return {path.relative_to(folder).as_posix(): path.read_bytes() for path in sorted(folder.rglob("*")) if path.is_file()}


# ---------------------------------------------------------------- create-batch


def test_create_batch_packs_the_folder_into_the_batch_of_the_option(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.md": "# H\n"})
    output = tmp_path / "out.txt"

    code = run_cli(["create-batch", str(folder), "-o", str(output)])

    assert code == 0
    assert output.read_bytes() == b"# >>> a.txt\nx\n\n# >>> sub/b.md\n# H\n"
    assert capsys.readouterr().out == f"Packed 2 files (1 KB) into {output.resolve()}\n"


def test_create_batch_says_one_file_for_one_file(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    output = tmp_path / "out.txt"

    run_cli(["create-batch", str(folder), "--output", str(output)])

    assert capsys.readouterr().out == f"Packed 1 file (1 KB) into {output.resolve()}\n"


def test_create_batch_without_arguments_packs_the_current_folder_into_a_batch_named_after_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    folder = _make(tmp_path / "mylib", {"a.txt": "x\n", "sub/b.txt": "y\n"})
    monkeypatch.chdir(folder)

    code = run_cli(["create-batch"])

    assert code == 0
    assert (folder / "mylib_batch.txt").read_bytes() == b"# >>> a.txt\nx\n\n# >>> sub/b.txt\ny\n"
    assert capsys.readouterr().out == f"Packed 2 files (1 KB) into {(folder / 'mylib_batch.txt').resolve()}\n"


def test_create_batch_run_twice_in_the_same_folder_does_not_pack_its_own_batch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = _make(tmp_path / "mylib", {"a.txt": "x\n"})
    monkeypatch.chdir(folder)

    run_cli(["create-batch"])
    first = (folder / "mylib_batch.txt").read_bytes()
    run_cli(["create-batch"])

    assert (folder / "mylib_batch.txt").read_bytes() == first == b"# >>> a.txt\nx\n"


def test_create_batch_with_a_dry_run_lists_the_files_and_writes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.md": "# H\n"})
    output = tmp_path / "out.txt"

    code = run_cli(["create-batch", str(folder), "-o", str(output), "--dry-run"])

    assert code == 0
    assert not output.exists()
    assert capsys.readouterr().out == f"a.txt\nsub/b.md\n\nDry run: 2 files would be packed into {output.resolve()}\n"


def test_create_batch_lists_the_files_it_left_out(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "c.bin": b"\x00", "m.txt": "# >>> trouble\n"})
    output = tmp_path / "out.txt"

    run_cli(["create-batch", str(folder), "-o", str(output)])

    assert capsys.readouterr().out == (
        "Left out: c.bin (not UTF-8 text)\n"
        "Left out: m.txt (has a line that starts with `# >>> `)\n"
        f"Packed 1 file (1 KB) into {output.resolve()}, 2 left out\n"
    )


def test_create_batch_with_a_depth_of_zero_packs_only_the_files_of_the_folder_itself(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.txt": "y\n"})
    output = tmp_path / "out.txt"

    code = run_cli(["create-batch", str(folder), "-o", str(output), "--max-depth", "0"])

    assert code == 0
    assert output.read_bytes() == b"# >>> a.txt\nx\n"


def test_a_batch_that_create_batch_made_is_made_into_files_again_by_create_files(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.md": "# H\n"})
    again = tmp_path / "again"
    again.mkdir()

    run_cli(["create-batch", str(folder), "-o", str(tmp_path / "out.txt")])
    code = run_cli(["create-files", str(tmp_path / "out.txt"), "-C", str(again)])

    assert code == 0
    assert _read_tree(again) == {"a.txt": b"x\n", "sub/b.md": b"# H\n"}
    capsys.readouterr()


# ---------------------------------------------------------------- create-bare-batch


def test_create_bare_batch_packs_the_python_code_without_its_words(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.py": '"""Doc."""\n# gone\nx = 1  # keep\n', "notes.md": "# not code\n"})
    output = tmp_path / "out.txt"

    code = run_cli(["create-bare-batch", str(folder), "-o", str(output)])

    assert code == 0
    assert output.read_bytes() == b"# >>> a.py\n\nx = 1  # keep\n"
    assert capsys.readouterr().out == f"Packed 1 file (1 KB) into {output.resolve()}\n"


def test_create_bare_batch_without_arguments_names_the_batch_after_the_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = _make(tmp_path / "mylib", {"a.py": "x = 1\n"})
    monkeypatch.chdir(folder)

    code = run_cli(["create-bare-batch"])

    assert code == 0
    assert (folder / "mylib_bare_batch.txt").read_bytes() == b"# >>> a.py\n\nx = 1\n"


def test_create_bare_batch_lists_a_file_that_is_not_python(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n", "bad.py": "def f(:\n"})
    output = tmp_path / "out.txt"

    run_cli(["create-bare-batch", str(folder), "-o", str(output)])

    assert capsys.readouterr().out == f"Left out: bad.py (not valid Python)\nPacked 1 file (1 KB) into {output.resolve()}, 1 left out\n"


# ---------------------------------------------------------------- both


@pytest.mark.parametrize("command", COMMANDS)
def test_a_dry_run_of_either_command_writes_nothing(tmp_path: Path, command: str) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n"})
    output = tmp_path / "out.txt"

    assert run_cli([command, str(folder), "-o", str(output), "--dry-run"]) == 0
    assert not output.exists()


@pytest.mark.parametrize("command", COMMANDS)
def test_a_folder_that_does_not_exist_ends_in_the_error_of_the_library_and_the_code_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], command: str
) -> None:
    code = run_cli([command, str(tmp_path / "nowhere"), "-o", str(tmp_path / "out.txt")])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_FOLDER_MISSING_ERROR: ")


@pytest.mark.parametrize("command", COMMANDS)
def test_a_negative_depth_ends_in_the_error_of_the_library_and_the_code_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], command: str
) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n"})

    code = run_cli([command, str(folder), "-o", str(tmp_path / "out.txt"), "--max-depth", "-1"])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR: ")


@pytest.mark.parametrize("command", COMMANDS)
def test_a_depth_that_is_no_number_is_refused_by_the_parser_with_the_code_2(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], command: str
) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n"})

    code = run_cli([command, str(folder), "--max-depth", "abc"])

    assert code == 2
    assert "invalid int value" in capsys.readouterr().err


@pytest.mark.parametrize("command", COMMANDS)
def test_nothing_to_pack_ends_in_the_error_of_the_library_and_the_code_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], command: str
) -> None:
    folder = _make(tmp_path / "lib", {"a.bin": b"\x00"})

    code = run_cli([command, str(folder), "-o", str(tmp_path / "out.txt")])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_NOTHING_TO_PACK_ERROR: ")


@pytest.mark.parametrize("command", COMMANDS)
def test_a_batch_that_is_a_folder_ends_in_the_error_of_the_library_and_the_code_1(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], command: str
) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n"})

    code = run_cli([command, str(folder), "-o", str(tmp_path)])

    assert code == 1
    assert capsys.readouterr().err.startswith("GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR: ")


@pytest.mark.parametrize("command", COMMANDS)
def test_the_help_of_either_command_ends_in_the_code_0_and_names_its_options(capsys: pytest.CaptureFixture[str], command: str) -> None:
    code = run_cli([command, "--help"])

    out = capsys.readouterr().out
    assert code == 0
    assert "--output" in out
    assert "--max-depth" in out
    assert "--dry-run" in out
