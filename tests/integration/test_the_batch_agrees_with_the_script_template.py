from importlib.machinery import SourceFileLoader
from pathlib import Path
from types import ModuleType

import pytest

import simplibs.guide
from simplibs.guide import GuideError, create_files, plan_batch
from simplibs.guide.cli._helpers._runners._tools import format_batch_report
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons import MARKER_PATTERN
from simplibs.guide.logic.load_manifest import load_manifest

TEMPLATE = Path(simplibs.guide.__file__).parent / "templates" / "scripts" / "create_files.py.tmpl"
BATCH_TEMPLATE_SOURCE = "scripts/create_files_batch.txt.tmpl"
TOOLS_FOLDER = "__DOC__/_tools"

# A batch with what the two have to agree on: a text before the first marker, a marker with spaces after the path, an empty
# file, a line that only looks like a marker, an indented content with an empty line inside, non-ASCII text, empty lines around.
BATCH = (
    "a text before the first marker\n"
    "# >>> src/a.py\n"
    "print(1)\n"
    "\n"
    "\n"
    "# >>> src/pkg/py.typed\n"
    "\n"
    "# >>> docs/n.md  \n"
    "#>>> not a marker\n"
    "    indented\n"
    "\n"
    "příliš žluťoučký\n"
    "\n"
    "# >>> deep/er/x.txt\n"
    "x\n"
)

# Batches that both refuse, in the way each has: the script raises `ValueError`, the library a `GuideError`.
REFUSED = {
    "no-marker": "no marker here\n",
    "parent": "# >>> ../x\na\n",
    "parent-in-the-middle": "# >>> a/../b\na\n",
    "root": "# >>> /x\na\n",
    "twice": "# >>> a\n1\n# >>> a\n2\n",
    "twice-with-a-dot": "# >>> a\n1\n# >>> ./a\n2\n",
}


def _load_script(folder: Path) -> ModuleType:
    """The script, copied as `_create_files.py` into `folder`, so that its own folder is the folder it writes into."""
    script = folder / "_create_files.py"
    script.write_bytes(TEMPLATE.read_bytes())
    loader = SourceFileLoader("create_files_script", str(script))
    module = ModuleType(loader.name)
    module.__file__ = str(script)
    loader.exec_module(module)
    return module


def _tree(folder: Path) -> dict[str, bytes]:
    # Without the script itself and without the bytecode that importing the script leaves in `__pycache__`.
    return {
        path.relative_to(folder).as_posix(): path.read_bytes()
        for path in sorted(folder.rglob("*"))
        if path.is_file() and path.name != "_create_files.py" and "__pycache__" not in path.parts
    }


def test_the_marker_is_that_of_the_script(tmp_path: Path) -> None:
    script = _load_script(tmp_path)

    assert MARKER_PATTERN.pattern == script.MARKER.pattern
    assert MARKER_PATTERN.flags == script.MARKER.flags


def test_the_default_batch_of_the_script_is_the_batch_that_the_manifest_puts_next_to_it(tmp_path: Path) -> None:
    script = _load_script(tmp_path)

    targets = [entry["target"] for entry in load_manifest()["templates"] if entry.get("source") == BATCH_TEMPLATE_SOURCE]

    assert targets == [f"{TOOLS_FOLDER}/{script.BATCH_FILE}"]


def test_the_plan_is_that_of_the_script(tmp_path: Path) -> None:
    script = _load_script(tmp_path)

    assert list(plan_batch(BATCH).items()) == [(path.as_posix(), content) for path, content in script.plan(BATCH)]


@pytest.mark.parametrize("text", [pytest.param(text, id=label) for label, text in REFUSED.items()])
def test_what_the_script_refuses_the_library_refuses_too(tmp_path: Path, text: str) -> None:
    script = _load_script(tmp_path)

    with pytest.raises(ValueError):
        script.plan(text)
    with pytest.raises(GuideError):
        plan_batch(text)


def test_a_first_folder_that_the_script_does_not_allow_is_refused_by_the_library_too(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    script = _load_script(tmp_path)
    monkeypatch.setattr(script, "ALLOWED_ROOTS", ("src",))

    with pytest.raises(ValueError):
        script.plan(BATCH)
    with pytest.raises(GuideError):
        plan_batch(BATCH, allowed_roots=("src",))


@pytest.mark.parametrize("eol", ["\n", "\r\n"], ids=["lf", "crlf"])
def test_the_same_files_are_written_as_by_the_script(tmp_path: Path, eol: str) -> None:
    by_script = tmp_path / "by_script"
    by_script.mkdir()
    batch = tmp_path / "batch.txt"
    batch.write_bytes(BATCH.replace("\n", eol).encode("utf-8"))
    script = _load_script(by_script)
    script.create_files(str(batch), False)

    by_library = tmp_path / "by_library"
    create_files(by_library, batch)

    assert _tree(by_library) == _tree(by_script)
    assert (by_library / "src" / "pkg" / "py.typed").read_bytes() == b""


def test_the_lines_that_are_printed_are_those_of_the_script(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    by_script = tmp_path / "by_script"
    by_script.mkdir()
    batch = tmp_path / "batch.txt"
    batch.write_text(BATCH, encoding="utf-8")
    script = _load_script(by_script)
    (by_script / "docs").mkdir()
    (by_script / "docs" / "n.md").write_text("old", encoding="utf-8")
    by_library = tmp_path / "by_library"
    (by_library / "docs").mkdir(parents=True)
    (by_library / "docs" / "n.md").write_text("old", encoding="utf-8")

    # The script and the command print the paths the same way, with `/` everywhere.
    script.create_files(str(batch), True)
    scripted_preview = capsys.readouterr().out
    script.create_files(str(batch), False)
    scripted_run = capsys.readouterr().out

    preview = "\n".join(format_batch_report(create_files(by_library, batch, dry_run=True), dry_run=True)) + "\n"
    run = "\n".join(format_batch_report(create_files(by_library, batch), dry_run=False)) + "\n"

    assert preview == scripted_preview
    assert run == scripted_run


def test_a_batch_that_starts_with_a_bom_gives_the_same_files_as_by_the_script(tmp_path: Path) -> None:
    # The BOM hides a marker only when the marker is the first thing in the file, so the batch starts with one.
    text = "# >>> first.txt\n1\n# >>> second.txt\n2\n"
    by_script = tmp_path / "by_script"
    by_script.mkdir()
    batch = tmp_path / "batch.txt"
    batch.write_bytes(b"\xef\xbb\xbf" + text.encode("utf-8"))
    script = _load_script(by_script)
    script.create_files(str(batch), False)

    by_library = tmp_path / "by_library"
    create_files(by_library, batch)

    assert _tree(by_library) == _tree(by_script)
    assert sorted(_tree(by_library)) == ["first.txt", "second.txt"]
