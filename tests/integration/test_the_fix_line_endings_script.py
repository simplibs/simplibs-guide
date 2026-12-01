import importlib.machinery
import importlib.util
from pathlib import Path
from types import ModuleType

import pytest

import simplibs.guide
from simplibs.guide import archive_folder, check_library, scaffold_library
from simplibs.guide.logic.load_manifest import load_manifest

TEMPLATE = Path(simplibs.guide.__file__).parent / "templates" / "scripts" / "fix_line_endings.py.tmpl"
TOOL = "__DOC__/_tools/_fix_line_endings.py"


def _load_script(path: Path = TEMPLATE) -> ModuleType:
    # The loader is given by hand, because `.tmpl` is a suffix that `importlib` does not know; the module then has
    # `__file__`, which `default_folder` of the script needs.
    loader = importlib.machinery.SourceFileLoader("fix_line_endings_script", str(path))
    spec = importlib.util.spec_from_file_location(loader.name, path, loader=loader)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


def _write(root: Path, name: str, data: bytes) -> Path:
    path = root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return path


def test_only_the_crlf_becomes_lf(tmp_path: Path) -> None:
    script = _load_script()
    _write(tmp_path, "a.py", b"x = 1\r\ny = 2\r\n")
    _write(tmp_path, "sub/b.md", b"one\r\n\r\ntwo\r\n")
    _write(tmp_path, "c.txt", b"already\nlf\n")

    code = script.main([str(tmp_path)])

    assert code == 0
    assert (tmp_path / "a.py").read_bytes() == b"x = 1\ny = 2\n"
    assert (tmp_path / "sub" / "b.md").read_bytes() == b"one\n\ntwo\n"
    assert (tmp_path / "c.txt").read_bytes() == b"already\nlf\n"


def test_a_dry_run_changes_nothing_and_says_what_would_change(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    script = _load_script()
    _write(tmp_path, "a.py", b"x = 1\r\n")

    script.main([str(tmp_path), "--dry-run"])

    assert (tmp_path / "a.py").read_bytes() == b"x = 1\r\n"
    output = capsys.readouterr().out
    assert "Would fix: a.py (1 line end)" in output
    assert "Dry run, nothing written: 1 file would change" in output


def test_a_second_run_changes_nothing(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    script = _load_script()
    _write(tmp_path, "a.py", b"x = 1\r\ny = 2\r\n")
    script.main([str(tmp_path)])
    capsys.readouterr()

    script.main([str(tmp_path)])

    assert (tmp_path / "a.py").read_bytes() == b"x = 1\ny = 2\n"
    assert "0 files changed, 1 already LF" in capsys.readouterr().out


def test_one_file_and_one_line_end_are_said_in_the_singular(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    script = _load_script()
    _write(tmp_path, "a.py", b"x = 1\r\n")

    script.main([str(tmp_path)])

    output = capsys.readouterr().out
    assert "Fixed: a.py (1 line end)" in output
    assert "1 file changed, 0 already LF" in output
    assert "1 files" not in output
    assert "1 line ends" not in output


def test_several_files_and_line_ends_are_said_in_the_plural(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    script = _load_script()
    _write(tmp_path, "a.py", b"x = 1\r\ny = 2\r\n")
    _write(tmp_path, "b.py", b"z = 3\r\n")

    script.main([str(tmp_path)])

    output = capsys.readouterr().out
    assert "Fixed: a.py (2 line ends)" in output
    assert "Fixed: b.py (1 line end)" in output
    assert "2 files changed, 0 already LF" in output


def test_what_is_not_utf8_text_is_left_alone(tmp_path: Path) -> None:
    script = _load_script()
    binary = b"\x89PNG\r\n\x1a\n\x00\x00\r\n"                     # a NUL byte: not text, although it holds CRLF
    other_encoding = "příliš\r\n".encode("cp1250")               # not valid UTF-8
    _write(tmp_path, "image.png", binary)
    _write(tmp_path, "old.txt", other_encoding)

    script.main([str(tmp_path)])

    assert (tmp_path / "image.png").read_bytes() == binary
    assert (tmp_path / "old.txt").read_bytes() == other_encoding


def test_the_folders_that_are_not_the_repository_are_left_alone(tmp_path: Path) -> None:
    script = _load_script()
    for name in [".git/HEAD", "src/__pycache__/a.txt", ".venv/lib/z.txt", ".pytest_cache/n.txt", "dist/a.txt", "build/a.txt", "demo.egg-info/PKG-INFO"]:
        _write(tmp_path, name, b"k\r\n")

    script.main([str(tmp_path)])

    for name in [".git/HEAD", "src/__pycache__/a.txt", ".venv/lib/z.txt", ".pytest_cache/n.txt", "dist/a.txt", "build/a.txt", "demo.egg-info/PKG-INFO"]:
        assert (tmp_path / name).read_bytes() == b"k\r\n", name


def test_dist_and_build_are_left_alone_only_in_the_root(tmp_path: Path) -> None:
    script = _load_script()
    _write(tmp_path, "src/simplibs/demo/build/mod.py", b"k\r\n")      # a package of that name is a part of the library
    _write(tmp_path, "pkg/dist/mod.py", b"k\r\n")

    script.main([str(tmp_path)])

    assert (tmp_path / "src" / "simplibs" / "demo" / "build" / "mod.py").read_bytes() == b"k\n"
    assert (tmp_path / "pkg" / "dist" / "mod.py").read_bytes() == b"k\n"


def test_a_bom_stays_and_a_lone_carriage_return_is_reported(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    script = _load_script()
    _write(tmp_path, "bom.txt", b"\xef\xbb\xbfone\r\ntwo\r\n")
    _write(tmp_path, "lone.txt", b"a\rb\r\nc\n")

    script.main([str(tmp_path)])

    assert (tmp_path / "bom.txt").read_bytes() == b"\xef\xbb\xbfone\ntwo\n"
    assert (tmp_path / "lone.txt").read_bytes() == b"a\rb\nc\n"
    assert "Warning: lone.txt still holds a lone carriage return" in capsys.readouterr().out


def test_a_folder_that_does_not_exist_is_refused(tmp_path: Path) -> None:
    script = _load_script()

    with pytest.raises(SystemExit) as refused:
        script.main([str(tmp_path / "nowhere")])

    assert refused.value.code == 2


def test_in_the_tools_folder_the_script_works_on_the_library_above_it(tmp_path: Path) -> None:
    library = tmp_path / "simplibs-demo"
    tool = _write(library, TOOL, TEMPLATE.read_bytes())
    _write(library, "src/a.py", b"x = 1\r\n")

    _load_script(tool).main([])

    assert (library / "src" / "a.py").read_bytes() == b"x = 1\n"


def test_anywhere_else_the_script_works_on_its_own_folder(tmp_path: Path) -> None:
    tool = _write(tmp_path, "tools/fix.py", TEMPLATE.read_bytes())
    _write(tmp_path, "tools/a.txt", b"x\r\n")
    _write(tmp_path, "other/b.txt", b"y\r\n")

    _load_script(tool).main([])

    assert (tmp_path / "tools" / "a.txt").read_bytes() == b"x\n"
    assert (tmp_path / "other" / "b.txt").read_bytes() == b"y\r\n"


def test_the_manifest_gives_the_tool_to_every_new_library_as_a_copy() -> None:
    entries = [entry for entry in load_manifest()["templates"] if entry["target"] == TOOL]

    assert len(entries) == 1
    assert entries[0]["kind"] == "copy"
    assert entries[0]["source"] == "scripts/fix_line_endings.py.tmpl"


def test_a_new_library_gets_the_tool_exactly_as_the_template_is(tmp_path: Path) -> None:
    library = tmp_path / "simplibs-demo"

    scaffold_library(library, year=2026)

    assert (library / TOOL).read_bytes() == TEMPLATE.read_bytes()


def test_the_check_and_the_zip_do_not_see_the_tool(tmp_path: Path) -> None:
    library = tmp_path / "simplibs-demo"
    scaffold_library(library, year=2026)

    findings = check_library(library)
    packed = archive_folder(library, dry_run=True)["files"]

    assert [finding["id"] for finding in findings if "_fix_line_endings" in finding["id"]] == []
    assert [path for path in packed if path.startswith("__DOC__")] == []
