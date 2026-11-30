import importlib.util
import random
import sys
from pathlib import Path

import pytest

import simplibs.guide
from simplibs.guide.cli import run_cli

SCRIPT = Path(simplibs.guide.__file__).parent / "templates" / "scripts" / "create_code_zip.py.tmpl"


@pytest.mark.parametrize(
    "files",
    [
        pytest.param({"a.txt": b"hello\n"}, id="a-tiny-zip-is-one-kilobyte-and-not-zero"),
        pytest.param({"a.txt": b"hello\n", "sub/b.txt": b"x" * 3000}, id="two-small-files"),
        pytest.param({"data.bin": random.Random(1).randbytes(5000)}, id="a-file-that-does-not-shrink"),
    ],
)
def test_the_zip_command_and_the_zip_script_say_the_same_line_for_a_real_run_with_the_same_size(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str], files: dict[str, bytes]
) -> None:
    source = tmp_path / "source"
    for relative, content in files.items():
        path = source / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    copy = tmp_path / "tools" / "_create_code_zip.py"
    copy.parent.mkdir()
    copy.write_bytes(SCRIPT.read_bytes())
    spec = importlib.util.spec_from_file_location("create_code_zip_copy", copy)
    assert spec is not None and spec.loader is not None
    script = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(script)
    by_command, by_script = tmp_path / "command.zip", tmp_path / "script.zip"

    run_cli(["zip", str(source), "-o", str(by_command)])
    said_by_command = capsys.readouterr().out.replace(str(by_command.resolve()), "<OUTPUT>")
    monkeypatch.setattr(sys, "argv", [str(copy), str(source), "-o", str(by_script)])
    script.main()
    said_by_script = capsys.readouterr().out.replace(str(by_script.resolve()), "<OUTPUT>")

    kilobytes = (by_script.stat().st_size + 1023) // 1024
    assert kilobytes >= 1
    assert said_by_command == said_by_script
    assert f"({kilobytes} KB)" in said_by_script
