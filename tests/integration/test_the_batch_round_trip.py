from pathlib import Path

import pytest

from simplibs.guide.logic.pack_and_unpack_batches import create_bare_batch, create_batch, create_files
from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_bare_batch import strip_python_source

# Every kind of edge that a batch has to carry: a BOM, CRLF, no line end at the end, an empty file, empty lines at the edges,
# an indented first line, a line of spaces, empty lines inside, letters with a diacritic, nested folders.
TREE: dict[str, bytes] = {
    "plain.txt": b"plain\n",
    "crlf.txt": b"one\r\ntwo\r\n",
    "no_line_end.txt": b"last line",
    "empty.txt": b"",
    "bom.txt": b"\xef\xbb\xbfbom\n",
    "edges.txt": b"\n\nbody\n\n\n",
    "indented.txt": b"  indented first line\n",
    "spaces.txt": b"   \n",
    "inside.txt": b"a\n\n\nb\n",
    "diacritics.txt": "žluťoučký kůň úpěl ďábelské ódy\n".encode("utf-8"),
    "nested/deeper/x.py": b"print(1)\n",
    "nested/y.md": b"# Heading\n",
}

PYTHON_TREE: dict[str, bytes] = {
    "a.py": b'#!/usr/bin/env python\n"""Doc."""\nimport os\nx = os.sep  # keep\n',
    "pkg/__init__.py": b"",
    "pkg/m.py": b'class A:\n    """Doc."""\n',
    "pkg/n.py": b"def f():\n    # inside\n    return 1\n\n\ndef g():\n    return 2\n",
    "crlf.py": b"x = 1\r\n# c\r\ny = 2\r\n",
    "bom.py": "\ufeffz = 3\n".encode("utf-8"),
}


def _make(folder: Path, files: dict[str, bytes]) -> Path:
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content)
    return folder


def _read_tree(folder: Path) -> dict[str, bytes]:
    return {path.relative_to(folder).as_posix(): path.read_bytes() for path in sorted(folder.rglob("*")) if path.is_file()}


def _after_the_rule_of_the_batch(content: bytes) -> bytes:
    """What a file becomes when it goes through a batch: LF, no empty line at the edges, one line end at the end, empty stays empty."""
    text = content.decode("utf-8").replace("\r\n", "\n").strip("\n")
    return (text + "\n").encode("utf-8") if text else b""


def _after_the_rule_of_the_bare_batch(content: bytes) -> bytes:
    return _after_the_rule_of_the_batch(strip_python_source(content.decode("utf-8").replace("\r\n", "\n")).encode("utf-8"))


def test_a_folder_that_is_packed_and_made_again_is_the_same_folder_after_the_rule_of_the_batch(tmp_path: Path) -> None:
    source = _make(tmp_path / "source", TREE)
    again = tmp_path / "again"
    again.mkdir()

    create_batch(source, output=tmp_path / "batch.txt")
    create_files(again, tmp_path / "batch.txt")

    assert _read_tree(again) == {name: _after_the_rule_of_the_batch(content) for name, content in TREE.items()}


def test_the_edges_that_the_tree_is_made_of_are_all_still_there_in_the_new_folder(tmp_path: Path) -> None:
    source = _make(tmp_path / "source", TREE)
    again = tmp_path / "again"
    again.mkdir()

    create_batch(source, output=tmp_path / "batch.txt")
    create_files(again, tmp_path / "batch.txt")
    tree = _read_tree(again)

    assert tree["bom.txt"].startswith(b"\xef\xbb\xbf")
    assert b"\r" not in tree["crlf.txt"]
    assert tree["no_line_end.txt"] == b"last line\n"
    assert tree["empty.txt"] == b""
    assert tree["indented.txt"].startswith(b"  ")
    assert tree["inside.txt"] == b"a\n\n\nb\n"
    assert tree["nested/deeper/x.py"] == b"print(1)\n"


def test_the_bare_batch_makes_the_stripped_code_of_every_python_file(tmp_path: Path) -> None:
    source = _make(tmp_path / "source", PYTHON_TREE)
    again = tmp_path / "again"
    again.mkdir()

    create_bare_batch(source, output=tmp_path / "bare.txt")
    create_files(again, tmp_path / "bare.txt")

    assert _read_tree(again) == {name: _after_the_rule_of_the_bare_batch(content) for name, content in PYTHON_TREE.items()}


def test_the_bare_batch_makes_only_the_python_files(tmp_path: Path) -> None:
    source = _make(tmp_path / "source", {**PYTHON_TREE, "notes.md": b"# not code\n", "data/x.json": b"{}\n"})
    again = tmp_path / "again"
    again.mkdir()

    create_bare_batch(source, output=tmp_path / "bare.txt")
    create_files(again, tmp_path / "bare.txt")

    assert set(_read_tree(again)) == set(PYTHON_TREE)


@pytest.mark.parametrize("bare", [False, True])
def test_a_second_round_gives_the_same_batch(tmp_path: Path, bare: bool) -> None:
    pack = create_bare_batch if bare else create_batch
    source = _make(tmp_path / "source", PYTHON_TREE if bare else TREE)
    again = tmp_path / "again"
    again.mkdir()

    pack(source, output=tmp_path / "first.txt")
    create_files(again, tmp_path / "first.txt")
    pack(again, output=tmp_path / "second.txt")

    assert (tmp_path / "second.txt").read_bytes() == (tmp_path / "first.txt").read_bytes()


def test_what_the_walk_leaves_out_and_the_files_that_are_not_text_do_not_come_back(tmp_path: Path) -> None:
    source = _make(
        tmp_path / "source",
        {
            "keep.txt": b"keep\n",
            ".git/config": b"git\n",
            "_old/old.txt": b"old\n",
            "pkg/__pycache__/m.txt": b"cache\n",
            "pkg/compiled.pyc": b"\x00\x01",
            "image.bin": b"\x89PNG\r\n\x1a\n\x00\x00",
            "marker.txt": b"# >>> trouble\n",
        },
    )
    again = tmp_path / "again"
    again.mkdir()

    report = create_batch(source, output=tmp_path / "batch.txt")
    create_files(again, tmp_path / "batch.txt")

    assert report["files"] == ["keep.txt"]
    assert set(report["skipped"]) == {"image.bin", "marker.txt"}
    assert _read_tree(again) == {"keep.txt": b"keep\n"}


def test_the_batch_inside_the_folder_does_not_come_back_into_the_new_folder(tmp_path: Path) -> None:
    source = _make(tmp_path / "source", {"a.txt": b"a\n", "sub/b.txt": b"b\n"})
    again = tmp_path / "again"
    again.mkdir()

    create_batch(source, output=source / "sub" / "batch.out")
    create_files(again, source / "sub" / "batch.out")

    assert _read_tree(again) == {"a.txt": b"a\n", "sub/b.txt": b"b\n"}


def test_files_that_are_made_again_over_files_that_exist_replace_them(tmp_path: Path) -> None:
    source = _make(tmp_path / "source", {"a.txt": b"new\n"})
    again = _make(tmp_path / "again", {"a.txt": b"old and longer\n", "keep.txt": b"stays\n"})

    create_batch(source, output=tmp_path / "batch.txt")
    create_files(again, tmp_path / "batch.txt")

    assert _read_tree(again) == {"a.txt": b"new\n", "keep.txt": b"stays\n"}
