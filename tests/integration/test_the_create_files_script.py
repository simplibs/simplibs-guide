import importlib.util
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

import simplibs.guide
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons import MARKER_PATTERN

SCRIPTS = Path(simplibs.guide.__file__).parent / "templates" / "scripts"
SCRIPT = SCRIPTS / "create_files.py.tmpl"
BATCH_TEMPLATE = SCRIPTS / "create_files_batch.txt.tmpl"
BATCH = "# >>> a.txt\nfirst\n\n# >>> sub/b.md\n# Heading\n"


def _install(folder: Path, batch: str | bytes | None = BATCH) -> tuple[ModuleType, Path]:
    """Copy the script into `folder`, a batch next to it, and load the script from there (so that its `__file__` is the copy)."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "_create_files.py"
    path.write_bytes(SCRIPT.read_bytes())
    if batch is not None:
        (folder / "_create_files_batch.txt").write_bytes(batch if isinstance(batch, bytes) else batch.encode("utf-8"))
    spec = importlib.util.spec_from_file_location("create_files_copy", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, path


def _library(tmp_path: Path) -> tuple[Path, Path]:
    """The library and the folder `__DOC__/_tools` in it, where the generator puts the script."""
    library = tmp_path / "simplibs-demo"
    return library, library / "__DOC__" / "_tools"


# ---------------------------------------------------------------- where the files are made


def test_a_script_in_the_doc_tools_folder_makes_the_files_in_the_library(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools)

    script.create_files("_create_files_batch.txt", False)

    assert (library / "a.txt").read_bytes() == b"first\n"
    assert (library / "sub" / "b.md").read_bytes() == b"# Heading\n"
    assert not (tools / "a.txt").exists()
    assert capsys.readouterr().out == "Created: a.txt\nCreated: sub/b.md\n\nFinished: 2 files processed.\n"


@pytest.mark.parametrize("where", ["tools", "project/_tools", "__DOC__/other"])
def test_a_script_anywhere_else_makes_the_files_next_to_itself(tmp_path: Path, capsys: pytest.CaptureFixture[str], where: str) -> None:
    folder = tmp_path / where
    script, _ = _install(folder)

    script.create_files("_create_files_batch.txt", False)

    assert (folder / "a.txt").read_bytes() == b"first\n"
    capsys.readouterr()


def test_a_relative_batch_is_taken_from_the_folder_of_the_script_and_not_from_the_current_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools)
    elsewhere = tmp_path / "elsewhere"
    elsewhere.mkdir()
    (elsewhere / "_create_files_batch.txt").write_text("# >>> decoy.txt\nd\n", encoding="utf-8")
    monkeypatch.chdir(elsewhere)

    script.create_files("_create_files_batch.txt", False)

    assert (library / "a.txt").is_file()
    assert not (library / "decoy.txt").exists()
    assert not (elsewhere / "decoy.txt").exists()
    capsys.readouterr()


def test_a_batch_that_is_given_with_its_whole_path_is_used_wherever_it_lies(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools, batch=None)
    batch = tmp_path / "somewhere" / "my.txt"
    batch.parent.mkdir()
    batch.write_text("# >>> from_my_batch.txt\nx\n", encoding="utf-8")

    script.create_files(str(batch), False)

    assert (library / "from_my_batch.txt").read_bytes() == b"x\n"
    capsys.readouterr()


# ---------------------------------------------------------------- what is written, and what is said


def test_a_second_run_says_that_the_files_were_overwritten_and_replaces_them(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, path = _install(tools)
    script.create_files("_create_files_batch.txt", False)
    capsys.readouterr()
    (tools / "_create_files_batch.txt").write_text("# >>> a.txt\nsecond\n\n# >>> sub/b.md\n# Heading\n", encoding="utf-8")

    script.create_files("_create_files_batch.txt", False)

    assert (library / "a.txt").read_bytes() == b"second\n"
    assert capsys.readouterr().out == "Overwritten: a.txt\nOverwritten: sub/b.md\n\nFinished: 2 files processed.\n"


def test_a_dry_run_says_what_would_happen_and_writes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools)
    (library / "a.txt").write_text("old\n", encoding="utf-8")

    script.create_files("_create_files_batch.txt", True)

    assert (library / "a.txt").read_text(encoding="utf-8") == "old\n"
    assert not (library / "sub").exists()
    assert capsys.readouterr().out == "Would overwrite: a.txt\nWould create: sub/b.md\n\nDry run, nothing written: 2 files planned.\n"


def test_one_file_is_said_in_the_singular_in_a_real_run_and_in_a_dry_run(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    _, tools = _library(tmp_path)
    script, _ = _install(tools, batch="# >>> only.txt\nx\n")

    script.create_files("_create_files_batch.txt", True)
    script.create_files("_create_files_batch.txt", False)

    out = capsys.readouterr().out
    assert "Dry run, nothing written: 1 file planned." in out
    assert "Finished: 1 file processed." in out


def test_an_empty_content_makes_an_empty_file_and_any_other_ends_with_one_line_end(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools, batch="# >>> py.typed\n# >>> text.txt\n\n\nbody\n\n\n")

    script.create_files("_create_files_batch.txt", False)

    assert (library / "py.typed").read_bytes() == b""
    assert (library / "text.txt").read_bytes() == b"body\n"
    capsys.readouterr()


def test_a_batch_with_windows_line_ends_gives_files_with_lf(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools, batch=b"# >>> a.txt\r\none\r\ntwo\r\n")

    script.create_files("_create_files_batch.txt", False)

    assert (library / "a.txt").read_bytes() == b"one\ntwo\n"
    capsys.readouterr()


def test_a_batch_that_starts_with_a_bom_is_read_and_the_bom_does_not_hide_the_first_marker(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools, batch=b"\xef\xbb\xbf# >>> a.txt\nx\n")

    script.create_files("_create_files_batch.txt", False)

    assert (library / "a.txt").read_bytes() == b"x\n"
    capsys.readouterr()


# ---------------------------------------------------------------- what is refused, before anything is written


def test_a_batch_without_a_marker_says_which_file_to_paste_into(tmp_path: Path) -> None:
    _, tools = _library(tmp_path)
    script, path = _install(tools, batch="nothing here\n")

    with pytest.raises(ValueError) as caught:
        script.create_files("_create_files_batch.txt", False)

    assert str(caught.value) == f"No marker lines found: paste a batch into the file {path.resolve().parent / '_create_files_batch.txt'}."


@pytest.mark.parametrize(
    ("batch", "message"),
    [
        pytest.param("# >>> ../outside.txt\nx\n", f"Invalid relative path: {Path('../outside.txt')}", id="a-path-that-leaves-the-folder"),
        pytest.param("# >>> /absolute.txt\nx\n", f"Invalid relative path: {Path('/absolute.txt')}", id="an-absolute-path"),
        pytest.param("# >>> a.txt\nx\n\n# >>> a.txt\ny\n", "The path is listed twice in one batch: a.txt", id="the-same-path-twice"),
    ],
)
def test_a_wrong_path_is_refused(tmp_path: Path, batch: str, message: str) -> None:
    _, tools = _library(tmp_path)
    script, _ = _install(tools, batch=batch)

    with pytest.raises(ValueError) as caught:
        script.create_files("_create_files_batch.txt", False)

    assert str(caught.value) == message


def test_nothing_is_written_when_a_path_further_down_is_wrong(tmp_path: Path) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools, batch="# >>> fine.txt\nx\n\n# >>> ../bad.txt\ny\n")

    with pytest.raises(ValueError):
        script.create_files("_create_files_batch.txt", False)

    assert not (library / "fine.txt").exists()


# ---------------------------------------------------------------- the batch that the generator puts next to the script


def test_the_trial_batch_has_exactly_one_marker_line_and_it_makes_the_trial_file() -> None:
    text = BATCH_TEMPLATE.read_text(encoding="utf-8")

    assert MARKER_PATTERN.findall(text) == ["_create_files_test.txt"]


def test_the_trial_batch_run_by_the_script_makes_the_trial_file_in_the_library(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    library, tools = _library(tmp_path)
    script, _ = _install(tools, batch=BATCH_TEMPLATE.read_bytes())

    script.create_files("_create_files_batch.txt", False)

    trial = (library / "_create_files_test.txt").read_text(encoding="utf-8")
    assert trial.startswith("This is a trial file made by `_create_files.py` from `_create_files_batch.txt`.")
    assert capsys.readouterr().out == "Created: _create_files_test.txt\n\nFinished: 1 file processed.\n"


# ---------------------------------------------------------------- the script as a program (one real process)


def test_the_script_run_as_a_program_makes_the_files_and_says_so(tmp_path: Path) -> None:
    library, tools = _library(tmp_path)
    _, path = _install(tools)

    result = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, cwd=tmp_path, timeout=60)

    assert result.returncode == 0, result.stderr
    assert result.stdout == "Created: a.txt\nCreated: sub/b.md\n\nFinished: 2 files processed.\n"
    assert (library / "sub" / "b.md").is_file()


def test_the_script_run_as_a_program_with_a_dry_run_writes_nothing(tmp_path: Path) -> None:
    library, tools = _library(tmp_path)
    _, path = _install(tools)

    result = subprocess.run([sys.executable, str(path), "--dry-run"], capture_output=True, text=True, cwd=tmp_path, timeout=60)

    assert result.returncode == 0, result.stderr
    assert result.stdout.endswith("Dry run, nothing written: 2 files planned.\n")
    assert not (library / "a.txt").exists()


def test_the_script_run_as_a_program_with_a_batch_without_a_marker_ends_with_error_and_a_message(tmp_path: Path) -> None:
    _, tools = _library(tmp_path)
    _, path = _install(tools, batch="no marker\n")

    result = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, cwd=tmp_path, timeout=60)

    assert result.returncode == 1
    assert result.stderr.startswith("ERROR: No marker lines found: paste a batch into the file ")
