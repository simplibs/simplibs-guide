import importlib.util
import sys
import zipfile
from pathlib import Path
from types import ModuleType

import pytest

import simplibs.guide
from simplibs.guide.cli import run_cli

SCRIPTS = Path(simplibs.guide.__file__).parent / "templates" / "scripts"

# A folder with every kind of file that a batch has to decide about: texts with every kind of edge, Python with every kind of word,
# files that are left out for their content (binary, a marker line, not UTF-8, not Python) and files that the walk leaves out.
TREE: dict[str, bytes] = {
    "plain.txt": b"plain\n",
    "crlf.txt": b"one\r\ntwo\r\n",
    "no_line_end.txt": b"last",
    "empty.txt": b"",
    "bom.txt": b"\xef\xbb\xbfbom\n",
    "edges.txt": b"\n\nbody\n\n\n",
    "diacritics.txt": "žluťoučký kůň\n".encode("utf-8"),
    "pkg/__init__.py": b"",
    "pkg/mod.py": b'"""Doc."""\n# gone\nimport os\n\n\ndef f():\n    """Doc."""\n    return os.sep  # keep\n',
    "pkg/doc_only.py": b'"""Only a docstring."""\n',
    "crlf.py": b"x = 1\r\n# c\r\ny = 2\r\n",
    "bom.py": "\ufeffz = 3\n".encode("utf-8"),
    "empty_class.py": b'class A:\n    """Doc."""\n',
    "bad.py": b"def f(:\n",
    "data.py": b'TEXT = """\n# >>> data\n"""\n',
    "binary.dat": b"\x00\x01\x02",
    "marker.txt": b"# >>> trouble\n",
    "latin.txt": b"caf\xe9\n",
    "_old/old.txt": b"old\n",
    "__DOC__/notes.txt": b"notes\n",
    ".git/config": b"git\n",
    "pkg/__pycache__/m.pyc": b"\x00",
    "x_batch.txt": b"left out in the root\n",
    "sub/x_batch.txt": b"packed below the root\n",
    "_create_files.py": b"tool = 'in the root'\n",
    "sub/_create_files.py": b"below = 'the root'\n",
}

COMMANDS = [
    pytest.param("create-batch", "create_batch", id="create-batch"),
    pytest.param("create-bare-batch", "create_bare_batch", id="create-bare-batch"),
]


def _make(folder: Path, files: dict[str, bytes]) -> Path:
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return folder


def _script(tmp_path: Path, template: str) -> tuple[ModuleType, Path]:
    tools = tmp_path / "tools"
    tools.mkdir(exist_ok=True)
    path = tools / f"_{template}.py"
    path.write_bytes((SCRIPTS / f"{template}.py.tmpl").read_bytes())
    spec = importlib.util.spec_from_file_location(f"{template}_copy", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module, path


def _said(capsys: pytest.CaptureFixture[str], output: Path) -> str:
    """What was printed, with the path of the output replaced (the command and the script write into different files)."""
    return capsys.readouterr().out.replace(str(output.resolve()), "<OUTPUT>")


# ---------------------------------------------------------------- the batch and the bare batch


@pytest.mark.parametrize(("command", "template"), COMMANDS)
def test_the_command_and_the_script_make_the_same_batch_byte_for_byte(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], command: str, template: str
) -> None:
    source = _make(tmp_path / "source", TREE)
    script, path = _script(tmp_path, template)
    by_command, by_script = tmp_path / "command.txt", tmp_path / "script.txt"

    assert run_cli([command, str(source), "-o", str(by_command)]) == 0
    monkeypatch.setattr(sys, "argv", [str(path), str(source), "-o", str(by_script)])
    assert script.main() == 0

    assert by_command.read_bytes() == by_script.read_bytes()
    assert len(by_command.read_bytes()) > 0
    capsys.readouterr()


@pytest.mark.parametrize(
    ("command", "template", "left_out"),
    [
        pytest.param(
            "create-batch",
            "create_batch",
            ["Left out: binary.dat (not UTF-8 text)", "Left out: marker.txt (has a line that starts with `# >>> `)", "Left out: latin.txt (not UTF-8 text)"],
            id="create-batch",
        ),
        pytest.param(
            "create-bare-batch",
            "create_bare_batch",
            ["Left out: bad.py (not valid Python)", "Left out: data.py (has a line that starts with `# >>> `)"],
            id="create-bare-batch",
        ),
    ],
)
def test_the_command_and_the_script_say_the_same_lines_for_a_real_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], command: str, template: str, left_out: list[str]
) -> None:
    source = _make(tmp_path / "source", TREE)
    script, path = _script(tmp_path, template)
    by_command, by_script = tmp_path / "command.txt", tmp_path / "script.txt"

    run_cli([command, str(source), "-o", str(by_command)])
    said_by_command = _said(capsys, by_command)
    monkeypatch.setattr(sys, "argv", [str(path), str(source), "-o", str(by_script)])
    script.main()
    said_by_script = _said(capsys, by_script)

    assert said_by_command == said_by_script
    for line in left_out:
        assert line in said_by_command.splitlines()


@pytest.mark.parametrize(("command", "template"), COMMANDS)
def test_the_command_and_the_script_say_the_same_lines_for_a_dry_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], command: str, template: str
) -> None:
    source = _make(tmp_path / "source", TREE)
    script, path = _script(tmp_path, template)
    by_command, by_script = tmp_path / "command.txt", tmp_path / "script.txt"

    run_cli([command, str(source), "-o", str(by_command), "--dry-run"])
    said_by_command = _said(capsys, by_command)
    monkeypatch.setattr(sys, "argv", [str(path), str(source), "-o", str(by_script), "--dry-run"])
    script.main()
    said_by_script = _said(capsys, by_script)

    assert said_by_command == said_by_script
    assert not by_command.exists()
    assert not by_script.exists()


@pytest.mark.parametrize("count", [1, 2])
@pytest.mark.parametrize(("command", "template"), COMMANDS)
def test_the_command_and_the_script_count_one_file_and_two_files_the_same_way(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], command: str, template: str, count: int
) -> None:
    source = _make(tmp_path / "source", {f"f{index}.py": f"x{index} = {index}\n".encode("utf-8") for index in range(count)})
    script, path = _script(tmp_path, template)
    by_command, by_script = tmp_path / "command.txt", tmp_path / "script.txt"
    word = "file" if count == 1 else "files"

    run_cli([command, str(source), "-o", str(by_command)])
    said_by_command = _said(capsys, by_command)
    monkeypatch.setattr(sys, "argv", [str(path), str(source), "-o", str(by_script)])
    script.main()
    said_by_script = _said(capsys, by_script)

    assert said_by_command == said_by_script == f"Packed {count} {word} (1 KB) into <OUTPUT>\n"


@pytest.mark.parametrize(
    ("command", "template", "packed_below_the_root"),
    [
        pytest.param("create-batch", "create_batch", ["sub/x_batch.txt", "sub/_create_files.py"], id="create-batch"),
        pytest.param("create-bare-batch", "create_bare_batch", ["sub/_create_files.py"], id="create-bare-batch"),
    ],
)
def test_the_script_leaves_out_what_the_walk_leaves_out_and_packs_what_only_looks_like_it(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], command: str, template: str, packed_below_the_root: list[str]
) -> None:
    source = _make(tmp_path / "source", TREE)
    script, path = _script(tmp_path, template)
    output = tmp_path / "script.txt"

    monkeypatch.setattr(sys, "argv", [str(path), str(source), "-o", str(output)])
    script.main()
    batch = output.read_text(encoding="utf-8")

    for left_out in ("# >>> _old/", "# >>> __DOC__/", "# >>> .git/", "__pycache__", "# >>> x_batch.txt\n", "# >>> _create_files.py\n"):
        assert left_out not in batch
    for path_below_the_root in packed_below_the_root:
        assert f"# >>> {path_below_the_root}\n" in batch
    capsys.readouterr()


# ---------------------------------------------------------------- the zip


def test_the_zip_command_and_the_zip_script_pack_the_same_files(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    source = _make(tmp_path / "source", TREE)
    script, path = _script(tmp_path, "create_code_zip")
    by_command, by_script = tmp_path / "command.zip", tmp_path / "script.zip"

    assert run_cli(["zip", str(source), "-o", str(by_command)]) == 0
    monkeypatch.setattr(sys, "argv", [str(path), str(source), "-o", str(by_script)])
    assert script.main() == 0

    with zipfile.ZipFile(by_command) as left, zipfile.ZipFile(by_script) as right:
        assert left.namelist() == right.namelist()
        assert [left.read(name) for name in left.namelist()] == [right.read(name) for name in right.namelist()]
    capsys.readouterr()


@pytest.mark.parametrize("count", [1, 2])
def test_the_zip_command_and_the_zip_script_say_the_same_lines_for_a_dry_run(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], count: int
) -> None:
    source = _make(tmp_path / "source", {f"f{index}.txt": b"x\n" for index in range(count)})
    script, path = _script(tmp_path, "create_code_zip")
    by_command, by_script = tmp_path / "command.zip", tmp_path / "script.zip"
    word = "file" if count == 1 else "files"

    run_cli(["zip", str(source), "-o", str(by_command), "--dry-run"])
    said_by_command = _said(capsys, by_command)
    monkeypatch.setattr(sys, "argv", [str(path), str(source), "-o", str(by_script), "--dry-run"])
    script.main()
    said_by_script = _said(capsys, by_script)

    assert said_by_command == said_by_script
    assert said_by_command.endswith(f"Dry run: {count} {word} would be packed into <OUTPUT>\n")


# ---------------------------------------------------------------- create-files


def test_the_command_and_the_script_make_the_same_files_and_say_the_same_lines(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    batch = "# >>> a.txt\nfirst\n\n# >>> sub/b.md\n# Heading\n\n# >>> py.typed\n\n# >>> sub/deeper/c.txt\nline one\r\nline two\r\n"
    by_command = tmp_path / "by_command"
    library = tmp_path / "simplibs-demo"
    tools = library / "__DOC__" / "_tools"
    tools.mkdir(parents=True)
    (tmp_path / "batch.txt").write_bytes(batch.encode("utf-8"))
    (tools / "_create_files_batch.txt").write_bytes(batch.encode("utf-8"))
    (tools / "_create_files.py").write_bytes((SCRIPTS / "create_files.py.tmpl").read_bytes())
    spec = importlib.util.spec_from_file_location("create_files_copy", tools / "_create_files.py")
    assert spec is not None and spec.loader is not None
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)

    assert run_cli(["create-files", str(tmp_path / "batch.txt"), "-C", str(by_command)]) == 0
    said_by_command = capsys.readouterr().out
    script.create_files("_create_files_batch.txt", False)
    said_by_script = capsys.readouterr().out

    def tree(root: Path) -> dict[str, bytes]:
        return {
            path.relative_to(root).as_posix(): path.read_bytes()
            for path in sorted(root.rglob("*"))
            if path.is_file() and "__DOC__" not in path.relative_to(root).parts
        }

    assert tree(by_command) == tree(library)
    assert said_by_command == said_by_script
