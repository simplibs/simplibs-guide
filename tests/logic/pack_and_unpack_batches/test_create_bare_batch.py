from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches import create_bare_batch


def _make(folder: Path, files: dict[str, str | bytes]) -> Path:
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return folder


def _text(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def test_only_the_python_files_are_packed_and_the_others_are_not_listed(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n", "b.txt": "y\n", "sub/c.py": "z = 2\n", "sub/d.md": "w\n", "stub.pyi": "v: int\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt")

    assert report["files"] == ["a.py", "sub/c.py"]
    assert report["skipped"] == {}


def test_the_comments_the_docstrings_and_the_design_notes_are_gone_and_one_empty_line_stands_under_the_marker(tmp_path: Path) -> None:
    source = (
        "#!/usr/bin/env python\n"
        '"""Module doc."""\n'
        "import os\n"
        "\n"
        "\n"
        "def f():\n"
        '    """Doc."""\n'
        "    # inside\n"
        "    return os.sep  # keep\n"
        "\n"
        '_DESIGN_NOTES = """\n# Notes\n"""\n'
    )
    folder = _make(tmp_path / "lib", {"a.py": source})

    create_bare_batch(folder, output=tmp_path / "out.txt")

    assert _text(tmp_path / "out.txt") == "# >>> a.py\n\nimport os\n\ndef f():\n    return os.sep  # keep\n"


def test_a_file_with_nothing_left_is_only_its_marker_line(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"pkg/__init__.py": "", "pkg/mod.py": '"""Only a docstring."""\n', "pkg/real.py": "x = 1\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt")

    assert report["files"] == ["pkg/__init__.py", "pkg/mod.py", "pkg/real.py"]
    assert _text(tmp_path / "out.txt") == "# >>> pkg/__init__.py\n\n# >>> pkg/mod.py\n\n# >>> pkg/real.py\n\nx = 1\n"


def test_a_class_with_only_a_docstring_keeps_a_body(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": 'class A:\n    """Doc."""\n'})

    create_bare_batch(folder, output=tmp_path / "out.txt")

    assert _text(tmp_path / "out.txt") == "# >>> a.py\n\nclass A:\n    ...\n"


@pytest.mark.parametrize(
    "source",
    [
        pytest.param("def f(:\n", id="a-syntax-error"),
        pytest.param('x = """never closed\n', id="an-unterminated-triple-quoted-string"),
        pytest.param("if x:\npass\n", id="a-missing-indentation"),
    ],
)
def test_a_file_that_is_not_python_is_left_out_and_named(tmp_path: Path, source: str) -> None:
    folder = _make(tmp_path / "lib", {"bad.py": source, "good.py": "x = 1\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt")

    assert report["files"] == ["good.py"]
    assert report["skipped"] == {"bad.py": "not valid Python"}


def test_a_python_file_that_is_not_text_is_left_out_as_not_text(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"latin.py": b"x = '\xe9'\n", "nul.py": b"x = 1\x00\n", "good.py": "x = 1\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt")

    assert report["files"] == ["good.py"]
    assert report["skipped"] == {"latin.py": "not UTF-8 text", "nul.py": "not UTF-8 text"}


def test_a_marker_that_stands_only_in_a_comment_does_not_leave_the_file_out(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "# >>> not.a.marker.any.more\nx = 1\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt")

    assert report["files"] == ["a.py"]
    assert report["skipped"] == {}
    assert _text(tmp_path / "out.txt") == "# >>> a.py\n\nx = 1\n"


def test_a_marker_that_stands_in_a_string_of_data_leaves_the_file_out(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": 'TEXT = """\n# >>> data\n"""\n', "ok.py": "x = 1\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt")

    assert report["files"] == ["ok.py"]
    assert report["skipped"] == {"a.py": "has a line that starts with `# >>> `"}


def test_a_bom_is_dropped_and_the_file_is_packed(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": b"\xef\xbb\xbfx = 1\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt")

    assert report["files"] == ["a.py"]
    assert (tmp_path / "out.txt").read_bytes() == b"# >>> a.py\n\nx = 1\n"


def test_a_file_with_crlf_is_read_with_lf_and_stripped(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": b"x = 1  # keep\r\n# gone\r\ny = 2\r\n"})

    create_bare_batch(folder, output=tmp_path / "out.txt")

    assert (tmp_path / "out.txt").read_bytes() == b"# >>> a.py\n\nx = 1  # keep\ny = 2\n"


def test_the_default_batch_is_named_after_the_folder_with_bare_batch_txt_and_lies_in_the_current_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    folder = _make(tmp_path / "work" / "mylib", {"a.py": "x = 1\n"})
    here = tmp_path / "here"
    here.mkdir()
    monkeypatch.chdir(here)

    report = create_bare_batch(folder)

    assert report["output"] == str((here / "mylib_bare_batch.txt").resolve())
    assert (here / "mylib_bare_batch.txt").is_file()


def test_a_preview_writes_nothing_and_lists_what_would_be_packed(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n", "bad.py": "def f(:\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt", dry_run=True)

    assert report["files"] == ["a.py"]
    assert report["skipped"] == {"bad.py": "not valid Python"}
    assert report["written"] is False
    assert not (tmp_path / "out.txt").exists()


def test_the_depth_is_passed_on(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x = 1\n", "sub/b.py": "y = 2\n"})

    report = create_bare_batch(folder, output=tmp_path / "out.txt", max_depth=0)

    assert report["files"] == ["a.py"]


def test_a_folder_without_a_python_file_raises_nothing_to_pack(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    with pytest.raises(GuideError) as caught:
        create_bare_batch(folder, output=tmp_path / "out.txt")

    assert caught.value.error_name == "GUIDE_BATCH_NOTHING_TO_PACK_ERROR"


def test_a_folder_that_does_not_exist_is_refused(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as caught:
        create_bare_batch(tmp_path / "nowhere")

    assert caught.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"
