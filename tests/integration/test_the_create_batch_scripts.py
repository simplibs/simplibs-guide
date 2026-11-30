import importlib.util
import subprocess
import sys
from pathlib import Path
from types import ModuleType

import pytest

import simplibs.guide

SCRIPTS = Path(simplibs.guide.__file__).parent / "templates" / "scripts"

KINDS = [
    pytest.param("create_batch", "_create_batch.py", "_batch.txt", id="create-batch"),
    pytest.param("create_bare_batch", "_create_bare_batch.py", "_bare_batch.txt", id="create-bare-batch"),
]


def _install(folder: Path, template: str, name: str) -> tuple[ModuleType, Path]:
    """Copy the script into `folder` under the name that the generator gives it, and load it from there."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / name
    path.write_bytes((SCRIPTS / f"{template}.py.tmpl").read_bytes())
    spec = importlib.util.spec_from_file_location(f"{template}_copy", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, path


def _make(folder: Path, files: dict[str, str | bytes]) -> Path:
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return folder


def _run(module: ModuleType, path: Path, monkeypatch: pytest.MonkeyPatch, *arguments: str) -> int:
    monkeypatch.setattr(sys, "argv", [str(path), *arguments])
    return module.main()


def _library(tmp_path: Path) -> tuple[Path, Path]:
    library = tmp_path / "simplibs-demo"
    return library, library / "__DOC__" / "_tools"


# ---------------------------------------------------------------- which folder, which batch


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_a_script_in_the_doc_tools_folder_packs_the_library_and_writes_the_batch_next_to_itself(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], template: str, name: str, suffix: str
) -> None:
    library, tools = _library(tmp_path)
    _make(library, {"a.py": "x = 1\n", "sub/b.py": "y = 2\n", "__DOC__/notes.py": "z = 3\n"})
    module, path = _install(tools, template, name)

    code = _run(module, path, monkeypatch)

    output = (tools / f"simplibs-demo{suffix}").resolve()
    assert code == 0
    assert output.is_file()
    assert capsys.readouterr().out == f"Packed 2 files (1 KB) into {output}\n"


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_a_script_anywhere_else_packs_its_own_folder_without_its_own_batch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], template: str, name: str, suffix: str
) -> None:
    folder = _make(tmp_path / "project", {"a.py": "x = 1\n"})
    module, path = _install(folder, template, name)

    first = _run(module, path, monkeypatch)
    capsys.readouterr()
    second = _run(module, path, monkeypatch)

    # The script itself is in the folder, and the batch is too; the root names and the mask leave both out.
    assert first == second == 0
    assert "a.py" in (folder / f"project{suffix}").read_text(encoding="utf-8")
    assert "_batch" not in (folder / f"project{suffix}").read_text(encoding="utf-8")
    assert name not in (folder / f"project{suffix}").read_text(encoding="utf-8")


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_a_folder_and_a_batch_that_are_given_win_over_the_defaults(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], template: str, name: str, suffix: str
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, template, name)
    folder = _make(tmp_path / "other", {"c.py": "w = 4\n"})
    output = tmp_path / "out" / "mine.txt"

    code = _run(module, path, monkeypatch, str(folder), "-o", str(output))

    assert code == 0
    assert output.is_file()
    assert "# >>> c.py\n" in output.read_text(encoding="utf-8")
    assert capsys.readouterr().out == f"Packed 1 file (1 KB) into {output.resolve()}\n"


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_a_relative_batch_is_taken_from_the_current_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], template: str, name: str, suffix: str
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, template, name)
    folder = _make(tmp_path / "other", {"c.py": "w = 4\n"})
    here = tmp_path / "here"
    here.mkdir()
    monkeypatch.chdir(here)

    _run(module, path, monkeypatch, str(folder), "-o", "rel.txt")

    assert (here / "rel.txt").is_file()
    capsys.readouterr()


# ---------------------------------------------------------------- what is said


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_a_dry_run_lists_the_files_the_ones_left_out_and_writes_nothing(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], template: str, name: str, suffix: str
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, template, name)
    folder = _make(tmp_path / "other", {"a.py": "x = 1\n", "bin.py": b"\x00", "data.py": 'TEXT = """\n# >>> data\n"""\n'})
    output = tmp_path / "out.txt"

    code = _run(module, path, monkeypatch, str(folder), "-o", str(output), "--dry-run")

    assert code == 0
    assert not output.exists()
    assert capsys.readouterr().out == (
        "a.py\n"
        "Left out: bin.py (not UTF-8 text)\n"
        "Left out: data.py (has a line that starts with `# >>> `)\n"
        "\n"
        f"Dry run: 1 file would be packed into {output.resolve()}, 2 left out\n"
    )


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_a_real_run_lists_the_files_that_were_left_out_before_the_closing_line(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], template: str, name: str, suffix: str
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, template, name)
    folder = _make(tmp_path / "other", {"a.py": "x = 1\n", "b.py": "y = 2\n", "bin.py": b"\x00"})
    output = tmp_path / "out.txt"

    _run(module, path, monkeypatch, str(folder), "-o", str(output))

    assert capsys.readouterr().out == f"Left out: bin.py (not UTF-8 text)\nPacked 2 files (1 KB) into {output.resolve()}, 1 left out\n"


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_a_dry_run_with_nothing_to_pack_is_no_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], template: str, name: str, suffix: str
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, template, name)
    folder = _make(tmp_path / "other", {"bin.py": b"\x00"})
    output = tmp_path / "out.txt"

    code = _run(module, path, monkeypatch, str(folder), "-o", str(output), "--dry-run")

    assert code == 0
    assert capsys.readouterr().out.splitlines()[-1] == f"Dry run: 0 files would be packed into {output.resolve()}, 1 left out"


# ---------------------------------------------------------------- what is refused: the usage error and the code 2


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
@pytest.mark.parametrize(
    ("arguments", "message"),
    [
        pytest.param(["{nowhere}"], "not a folder: ", id="a-folder-that-does-not-exist"),
        pytest.param(["{folder}", "-o", "{folder_as_output}"], "the batch must be a file, not a folder: ", id="a-batch-that-is-a-folder"),
        pytest.param(["{empty}", "-o", "{output}"], "no file is left to pack", id="nothing-to-pack"),
        pytest.param(["{folder}", "-o", "{blocked}"], "cannot write the batch: ", id="a-write-that-the-disk-refuses"),
    ],
)
def test_a_wrong_usage_ends_with_the_code_2_and_the_message(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
    capsys: pytest.CaptureFixture[str],
    template: str,
    name: str,
    suffix: str,
    arguments: list[str],
    message: str,
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, template, name)
    folder = _make(tmp_path / "other", {"a.py": "x = 1\n"})
    empty = _make(tmp_path / "empty", {"bin.py": b"\x00"})
    blocker = tmp_path / "blocker"
    blocker.write_text("a file where the folder of the batch should be", encoding="utf-8")
    values = {
        "{nowhere}": str(tmp_path / "nowhere"),
        "{folder}": str(folder),
        "{folder_as_output}": str(tmp_path),
        "{empty}": str(empty),
        "{output}": str(tmp_path / "out.txt"),
        "{blocked}": str(blocker / "out.txt"),
    }

    with pytest.raises(SystemExit) as caught:
        _run(module, path, monkeypatch, *[values[argument] if argument in values else argument for argument in arguments])

    assert caught.value.code == 2
    assert message in capsys.readouterr().err


# ---------------------------------------------------------------- the bare script only


def test_the_bare_script_packs_only_the_python_files_and_without_their_comments_and_docstrings(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, "create_bare_batch", "_create_bare_batch.py")
    folder = _make(tmp_path / "other", {"a.py": '"""Doc."""\n# gone\nx = 1  # keep\n', "notes.md": "# not code\n"})
    output = tmp_path / "out.txt"

    _run(module, path, monkeypatch, str(folder), "-o", str(output))

    assert output.read_bytes() == b"# >>> a.py\n\nx = 1  # keep\n"
    capsys.readouterr()


def test_the_bare_script_leaves_out_a_python_file_that_is_not_python(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _, tools = _library(tmp_path)
    module, path = _install(tools, "create_bare_batch", "_create_bare_batch.py")
    folder = _make(tmp_path / "other", {"a.py": "x = 1\n", "bad.py": "def f(:\n"})
    output = tmp_path / "out.txt"

    _run(module, path, monkeypatch, str(folder), "-o", str(output))

    assert capsys.readouterr().out == f"Left out: bad.py (not valid Python)\nPacked 1 file (1 KB) into {output.resolve()}, 1 left out\n"


# ---------------------------------------------------------------- the script as a program (one real process each)


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_the_script_run_as_a_program_with_a_dry_run_in_the_doc_tools_folder_lists_the_library(
    tmp_path: Path, template: str, name: str, suffix: str
) -> None:
    library, tools = _library(tmp_path)
    _make(library, {"a.py": "x = 1\n"})
    _, path = _install(tools, template, name)

    result = subprocess.run([sys.executable, str(path), "--dry-run"], capture_output=True, text=True, cwd=tmp_path, timeout=60)

    assert result.returncode == 0, result.stderr
    assert result.stdout.splitlines()[0] == "a.py"
    assert result.stdout.splitlines()[-1].startswith("Dry run: 1 file would be packed into ")
    assert not list(tools.glob("*_batch.txt"))


@pytest.mark.parametrize(("template", "name", "suffix"), KINDS)
def test_the_script_run_as_a_program_with_a_wrong_folder_ends_with_the_code_2_and_the_usage(
    tmp_path: Path, template: str, name: str, suffix: str
) -> None:
    _, tools = _library(tmp_path)
    _, path = _install(tools, template, name)

    result = subprocess.run([sys.executable, str(path), str(tmp_path / "nowhere")], capture_output=True, text=True, cwd=tmp_path, timeout=60)

    assert result.returncode == 2
    assert "usage:" in result.stderr
    assert "not a folder: " in result.stderr
