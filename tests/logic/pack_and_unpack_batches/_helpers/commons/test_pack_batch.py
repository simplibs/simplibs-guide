from pathlib import Path
from typing import Any

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches import BatchBuildReport
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._constants import MARKER_LINE_REASON, NOT_PYTHON_REASON, NOT_TEXT_REASON
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons import pack_batch
from simplibs.guide.logic.pack_and_unpack_batches._helpers.plan_batch import split_batch


def _make(folder: Path, files: dict[str, str | bytes]) -> Path:
    """Make the files (text as UTF-8, bytes as they are) in the folder, and give the folder back."""
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return folder


def _pack(folder: Path, **options: Any) -> BatchBuildReport:
    """Pack the folder; the batch goes next to the folder (`batch.txt`) unless the options say otherwise."""
    arguments: dict[str, Any] = {"output": folder.parent / "batch.txt", "default_suffix": "_batch.txt", "dry_run": False, "max_depth": None}
    arguments.update(options)
    return pack_batch(folder, **arguments)


def _text(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


# ---------------------------------------------------------------- what the batch looks like


def test_a_block_for_each_file_with_one_empty_line_between_them_and_a_line_end_at_the_end(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "1\n", "b.txt": "2\n"})

    _pack(folder)

    assert _text(tmp_path / "batch.txt") == "# >>> a.txt\n1\n\n# >>> b.txt\n2\n"


def test_one_file_gives_one_block_with_one_line_end_at_the_end(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    _pack(folder)

    assert _text(tmp_path / "batch.txt") == "# >>> a.txt\nx\n"


def test_the_batch_has_only_lf_even_when_a_file_has_crlf(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": b"one\r\ntwo\r\n"})

    _pack(folder)

    assert (tmp_path / "batch.txt").read_bytes() == b"# >>> a.txt\none\ntwo\n"


def test_a_bom_is_kept_in_the_text_of_the_file(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": b"\xef\xbb\xbfx\n"})

    _pack(folder)

    assert _text(tmp_path / "batch.txt") == "# >>> a.txt\n\ufeffx\n"


def test_a_lone_cr_is_not_a_line_end_and_stays(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": b"a\rb\n"})

    _pack(folder)

    assert (tmp_path / "batch.txt").read_bytes() == b"# >>> a.txt\na\rb\n"


@pytest.mark.parametrize(
    ("content", "block"),
    [
        pytest.param("\n\nbody\n\n\n", "# >>> a.txt\nbody\n", id="the-empty-lines-at-the-start-and-the-end-are-cut"),
        pytest.param("last", "# >>> a.txt\nlast\n", id="a-file-without-a-line-end-gets-one"),
        pytest.param("a\n\n\nb\n", "# >>> a.txt\na\n\n\nb\n", id="the-empty-lines-inside-stay"),
        pytest.param("  indented\n", "# >>> a.txt\n  indented\n", id="the-spaces-at-the-start-stay"),
        pytest.param("", "# >>> a.txt\n", id="an-empty-file-is-only-its-marker-line"),
        pytest.param("\n\n", "# >>> a.txt\n", id="a-file-of-empty-lines-is-only-its-marker-line"),
    ],
)
def test_the_edges_of_a_file_are_cleaned_and_what_is_inside_stays(tmp_path: Path, content: str, block: str) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": content})

    _pack(folder)

    assert _text(tmp_path / "batch.txt") == block


def test_the_text_is_written_as_utf_8(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "žluťoučký kůň\n"})

    _pack(folder)

    assert _text(tmp_path / "batch.txt") == "# >>> a.txt\nžluťoučký kůň\n"


def test_the_files_come_root_first_then_the_folders_alphabetically_and_in_the_batch_in_the_same_order(tmp_path: Path) -> None:
    folder = _make(
        tmp_path / "lib",
        {"b.txt": "b\n", "a.txt": "a\n", "sub/z.txt": "z\n", "sub/a.txt": "sa\n", "sub/deeper/c.txt": "c\n", "adir/x.txt": "x\n"},
    )

    report = _pack(folder)

    expected = ["a.txt", "b.txt", "adir/x.txt", "sub/a.txt", "sub/z.txt", "sub/deeper/c.txt"]
    assert report["files"] == expected
    assert [path for path, _ in split_batch(_text(tmp_path / "batch.txt"))] == expected


def test_the_paths_are_written_with_a_slash(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"sub/deeper/a.txt": "x\n"})

    report = _pack(folder)

    assert report["files"] == ["sub/deeper/a.txt"]
    assert "# >>> sub/deeper/a.txt\n" in _text(tmp_path / "batch.txt")


def test_the_files_of_the_folder_are_not_changed(tmp_path: Path) -> None:
    files: dict[str, str | bytes] = {"a.txt": b"one\r\ntwo\r\n", "sub/b.txt": b"\n\nx", "c.bin": b"\x00\x01"}
    folder = _make(tmp_path / "lib", files)

    _pack(folder)

    assert {name: (folder / name).read_bytes() for name in files} == files


# ---------------------------------------------------------------- the report


def test_the_report_has_the_keys_of_the_batch_build_report(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    report = _pack(folder)

    assert set(report) == {"folder", "output", "files", "skipped", "written", "size_kb"}
    assert report["files"] == ["a.txt"]
    assert report["skipped"] == {}
    assert report["written"] is True


def test_the_folder_and_the_batch_in_the_report_are_absolute_and_resolved(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    _make(tmp_path / "lib", {"a.txt": "x\n"})
    monkeypatch.chdir(tmp_path)

    report = _pack(Path("lib"), output=Path("out") / "b.txt")

    assert report["folder"] == str((tmp_path / "lib").resolve())
    assert report["output"] == str((tmp_path / "out" / "b.txt").resolve())


@pytest.mark.parametrize(
    ("length", "kilobytes"),
    [
        pytest.param(1, 1, id="a-tiny-batch-is-one-kilobyte-and-not-zero"),
        pytest.param(1011, 1, id="exactly-1024-bytes"),
        pytest.param(1012, 2, id="1025-bytes-round-up"),
        pytest.param(2035, 2, id="exactly-2048-bytes"),
        pytest.param(2036, 3, id="2049-bytes-round-up"),
    ],
)
def test_the_size_is_rounded_up_to_whole_kilobytes(tmp_path: Path, length: int, kilobytes: int) -> None:
    # The marker line `# >>> a.txt` + a line end is 12 bytes, the text is `length` letters and one line end.
    folder = _make(tmp_path / "lib", {"a.txt": "x" * length + "\n"})

    report = _pack(folder)

    assert (tmp_path / "batch.txt").stat().st_size == length + 13
    assert report["size_kb"] == kilobytes


# ---------------------------------------------------------------- the batch that is written


def test_the_default_batch_is_named_after_the_folder_and_lies_in_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = _make(tmp_path / "work" / "mylib", {"a.txt": "x\n"})
    here = tmp_path / "here"
    here.mkdir()
    monkeypatch.chdir(here)

    report = pack_batch(folder, output=None, default_suffix="_batch.txt", dry_run=False, max_depth=None)

    assert report["output"] == str((here / "mylib_batch.txt").resolve())
    assert (here / "mylib_batch.txt").is_file()
    assert not (folder / "mylib_batch.txt").exists()


def test_the_suffix_of_the_default_name_is_the_one_that_is_given(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = _make(tmp_path / "work" / "mylib", {"a.txt": "x\n"})
    here = tmp_path / "here"
    here.mkdir()
    monkeypatch.chdir(here)

    report = pack_batch(folder, output=None, default_suffix="_bare_batch.txt", dry_run=False, max_depth=None)

    assert report["output"] == str((here / "mylib_bare_batch.txt").resolve())


def test_a_relative_batch_is_taken_from_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    monkeypatch.chdir(tmp_path)

    _pack(folder, output=Path("rel") / "out.txt")

    assert (tmp_path / "rel" / "out.txt").is_file()


def test_the_folders_of_the_batch_that_are_missing_are_made(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    output = tmp_path / "new" / "deeper" / "out.txt"

    _pack(folder, output=output)

    assert output.is_file()


def test_a_batch_that_exists_is_written_again(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    output = _make(tmp_path / "out", {"b.txt": "old text that is much longer than the new one\n"}) / "b.txt"

    _pack(folder, output=output)

    assert _text(output) == "# >>> a.txt\nx\n"


def test_the_batch_that_lies_in_the_folder_is_left_out_whatever_way_its_path_is_written(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.txt": "y\n"})
    output = folder / "sub" / "out.txt"

    first = _pack(folder, output=output)
    second = _pack(folder, output=folder / "sub" / ".." / "sub" / "out.txt")

    assert first["files"] == second["files"] == ["a.txt", "sub/b.txt"]


def test_a_file_is_left_out_as_the_batch_only_by_its_path_and_not_by_its_name(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/out.txt": "plain\n"})

    report = _pack(folder, output=tmp_path / "other.txt")

    assert report["files"] == ["a.txt", "sub/out.txt"]


def test_a_batch_of_an_earlier_run_that_lies_in_the_folder_is_left_out_for_its_marker_lines(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.txt": "y\n"})
    _pack(folder, output=folder / "sub" / "out.txt")

    report = _pack(folder, output=tmp_path / "other.txt")

    assert report["files"] == ["a.txt", "sub/b.txt"]
    assert report["skipped"] == {"sub/out.txt": MARKER_LINE_REASON}


# ---------------------------------------------------------------- the preview


def test_a_preview_writes_nothing_and_says_what_would_be_packed(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "b.bin": b"\x00"})
    output = tmp_path / "new" / "out.txt"

    report = _pack(folder, output=output, dry_run=True)

    assert report["files"] == ["a.txt"]
    assert report["skipped"] == {"b.bin": NOT_TEXT_REASON}
    assert report["written"] is False
    assert report["size_kb"] == 0
    assert report["output"] == str(output.resolve())
    assert not output.exists()
    assert not output.parent.exists()


def test_a_preview_of_a_folder_with_nothing_to_pack_does_not_raise(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.bin": b"\x00", "b.bin": b"\x00"})

    report = _pack(folder, dry_run=True)

    assert report["files"] == []
    assert report["skipped"] == {"a.bin": NOT_TEXT_REASON, "b.bin": NOT_TEXT_REASON}
    assert report["written"] is False


def test_a_preview_of_an_empty_folder_does_not_raise(tmp_path: Path) -> None:
    folder = tmp_path / "lib"
    folder.mkdir()

    report = _pack(folder, dry_run=True)

    assert report["files"] == []
    assert report["skipped"] == {}
    assert report["written"] is False
    assert report["size_kb"] == 0


# ---------------------------------------------------------------- the files that are left out


def test_a_file_with_a_zero_byte_is_left_out_and_named(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"bin.dat": b"a\x00b", "ok.txt": "x\n"})

    report = _pack(folder)

    assert report["files"] == ["ok.txt"]
    assert report["skipped"] == {"bin.dat": NOT_TEXT_REASON}
    assert "bin.dat" not in _text(tmp_path / "batch.txt")


def test_a_file_that_is_not_utf_8_is_left_out_and_named(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"latin.txt": b"caf\xe9\n", "ok.txt": "x\n"})

    report = _pack(folder)

    assert report["files"] == ["ok.txt"]
    assert report["skipped"] == {"latin.txt": NOT_TEXT_REASON}


@pytest.mark.revocable_permissions
def test_a_file_that_cannot_be_read_is_left_out_and_named(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"secret.txt": "x\n", "ok.txt": "y\n"})
    (folder / "secret.txt").chmod(0o000)

    try:
        report = _pack(folder)
    finally:
        (folder / "secret.txt").chmod(0o600)

    assert report["files"] == ["ok.txt"]
    assert report["skipped"] == {"secret.txt": NOT_TEXT_REASON}


def test_a_file_with_a_marker_line_is_left_out_and_named(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"m.txt": "a\n# >>> b\nc\n", "ok.txt": "x\n"})

    report = _pack(folder)

    assert report["files"] == ["ok.txt"]
    assert report["skipped"] == {"m.txt": MARKER_LINE_REASON}


def test_a_marker_that_does_not_start_a_line_is_no_marker(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"indented.txt": "  # >>> b\n", "inside.txt": "x = '# >>> a'\n"})

    report = _pack(folder)

    assert report["files"] == ["indented.txt", "inside.txt"]
    assert report["skipped"] == {}


def test_the_files_that_are_left_out_come_in_the_order_of_the_walk(tmp_path: Path) -> None:
    folder = _make(
        tmp_path / "lib",
        {"z.txt": "x\n", "a.dat": b"\x00", "b/ok.txt": "y\n", "b/bin.dat": b"\x00", "c/inner/deep.dat": b"\x00"},
    )

    report = _pack(folder)

    assert list(report["skipped"]) == ["a.dat", "b/bin.dat", "c/inner/deep.dat"]
    assert report["files"] == ["z.txt", "b/ok.txt"]


# ---------------------------------------------------------------- nothing to pack


def test_a_real_run_with_nothing_to_pack_raises_and_says_how_many_files_were_left_out(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.bin": b"\x00", "b.bin": b"\x00"})

    with pytest.raises(GuideError) as caught:
        _pack(folder)

    assert caught.value.error_name == "GUIDE_BATCH_NOTHING_TO_PACK_ERROR"
    assert caught.value.what == "No file is left to pack into the batch (2 left out)."
    assert caught.value.value == str(folder.resolve())


def test_a_real_run_with_an_empty_folder_raises_with_nothing_left_out(tmp_path: Path) -> None:
    folder = tmp_path / "lib"
    folder.mkdir()

    with pytest.raises(GuideError) as caught:
        _pack(folder)

    assert caught.value.error_name == "GUIDE_BATCH_NOTHING_TO_PACK_ERROR"
    assert caught.value.what == "No file is left to pack into the batch (0 left out)."


def test_nothing_is_written_and_no_folder_is_made_when_there_is_nothing_to_pack(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.bin": b"\x00"})
    output = tmp_path / "new" / "out.txt"

    with pytest.raises(GuideError):
        _pack(folder, output=output)

    assert not output.parent.exists()


# ---------------------------------------------------------------- the depth


@pytest.mark.parametrize(
    ("max_depth", "expected"),
    [
        pytest.param(0, ["a.txt"], id="0-is-the-files-of-the-folder-itself"),
        pytest.param(1, ["a.txt", "l1/b.txt"], id="1-is-one-level-of-folders-below"),
        pytest.param(2, ["a.txt", "l1/b.txt", "l1/l2/c.txt"], id="2-is-two-levels"),
        pytest.param(9, ["a.txt", "l1/b.txt", "l1/l2/c.txt"], id="a-limit-far-below-the-deepest-file"),
        pytest.param(None, ["a.txt", "l1/b.txt", "l1/l2/c.txt"], id="no-limit"),
    ],
)
def test_only_the_files_within_the_depth_are_packed(tmp_path: Path, max_depth: int | None, expected: list[str]) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "a\n", "l1/b.txt": "b\n", "l1/l2/c.txt": "c\n"})

    report = _pack(folder, max_depth=max_depth)

    assert report["files"] == expected


def test_the_files_that_lie_too_deep_are_not_listed_as_left_out(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "a\n", "l1/b.bin": b"\x00"})

    report = _pack(folder, max_depth=0)

    assert report["skipped"] == {}


@pytest.mark.parametrize("dry_run", [False, True])
def test_a_negative_depth_is_refused_also_in_a_preview(tmp_path: Path, dry_run: bool) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    with pytest.raises(GuideError) as caught:
        _pack(folder, max_depth=-1, dry_run=dry_run)

    assert caught.value.error_name == "GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR"


# ---------------------------------------------------------------- the checks, and their order


@pytest.mark.parametrize("dry_run", [False, True])
def test_a_folder_that_does_not_exist_is_refused_also_in_a_preview(tmp_path: Path, dry_run: bool) -> None:
    with pytest.raises(GuideError) as caught:
        _pack(tmp_path / "nowhere", dry_run=dry_run)

    assert caught.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"


def test_a_file_is_not_a_folder_to_pack(tmp_path: Path) -> None:
    file = tmp_path / "a.txt"
    file.write_text("x", encoding="utf-8")

    with pytest.raises(GuideError) as caught:
        _pack(file)

    assert caught.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"


@pytest.mark.parametrize("dry_run", [False, True])
def test_a_batch_that_is_a_folder_is_refused_also_in_a_preview(tmp_path: Path, dry_run: bool) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    output = tmp_path / "out"
    output.mkdir()

    with pytest.raises(GuideError) as caught:
        _pack(folder, output=output, dry_run=dry_run)

    assert caught.value.error_name == "GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR"
    assert caught.value.value == str(output.resolve())


def test_a_folder_that_does_not_exist_wins_over_a_negative_depth(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as caught:
        _pack(tmp_path / "nowhere", max_depth=-1)

    assert caught.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"


def test_a_negative_depth_wins_over_a_batch_that_is_a_folder(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    with pytest.raises(GuideError) as caught:
        _pack(folder, output=tmp_path, max_depth=-1)

    assert caught.value.error_name == "GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR"


def test_a_folder_that_does_not_exist_wins_over_a_batch_that_is_a_folder(tmp_path: Path) -> None:
    with pytest.raises(GuideError) as caught:
        _pack(tmp_path / "nowhere", output=tmp_path)

    assert caught.value.error_name == "GUIDE_BATCH_FOLDER_MISSING_ERROR"


def test_the_checks_come_before_anything_is_read_or_written(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    output = tmp_path / "new" / "out.txt"

    with pytest.raises(GuideError):
        _pack(folder, output=output, max_depth=-5)

    assert not output.parent.exists()


# ---------------------------------------------------------------- the disk refuses


def test_a_write_that_the_disk_refuses_gives_the_error_of_the_library_and_not_a_traceback(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    blocker = tmp_path / "blocker"
    blocker.write_text("I am a file where the folder of the batch should be", encoding="utf-8")

    with pytest.raises(GuideError) as caught:
        _pack(folder, output=blocker / "out.txt")

    assert caught.value.error_name == "GUIDE_BATCH_WRITE_FAILED_ERROR"
    assert caught.value.what.startswith("The disk did not let the files be written: ")
    assert Path(caught.value.value).name == "blocker"


# ---------------------------------------------------------------- the lists of the walk apply


@pytest.mark.parametrize(
    "path",
    [
        ".git/config",
        ".venv/lib.txt",
        "_old/a.txt",
        "src/_old/b.txt",
        "__DOC__/d.txt",
        "dist/x.txt",
        "build/y.txt",
        "pkg/__pycache__/m.txt",
        "a.pyc",
        "x_batch.txt",
        "_create_files.py",
    ],
)
def test_what_the_walk_leaves_out_is_not_packed(tmp_path: Path, path: str) -> None:
    folder = _make(tmp_path / "lib", {"keep.txt": "x\n", path: "left out\n"})

    report = _pack(folder)

    assert report["files"] == ["keep.txt"]
    assert report["skipped"] == {}


@pytest.mark.parametrize(
    "path",
    ["src/__DOC__/d.txt", "src/dist/x.txt", "pkg/x_batch.txt", "sub/_create_files.py", "_old2/a.txt", "old/b.txt"],
)
def test_what_only_looks_like_a_thing_that_is_left_out_is_packed(tmp_path: Path, path: str) -> None:
    folder = _make(tmp_path / "lib", {"keep.txt": "x\n", path: "packed\n"})

    report = _pack(folder)

    assert path in report["files"]


# ---------------------------------------------------------------- the options of the shaping


def test_only_the_files_with_the_extension_are_packed_and_the_others_are_not_listed(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": "x\n", "b.txt": "y\n", "sub/c.py": "z\n", "stub.pyi": "w\n", "d.bin": b"\x00"})

    report = _pack(folder, only_extension=".py")

    assert report["files"] == ["a.py", "sub/c.py"]
    assert report["skipped"] == {}


def test_the_shape_is_applied_to_the_text_of_each_file(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "hello\n"})

    _pack(folder, shape=str.upper)

    assert _text(tmp_path / "batch.txt") == "# >>> a.txt\nHELLO\n"


def test_the_shape_gets_the_text_with_lf_and_the_whole_text(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": b"one\r\ntwo\r\n"})
    seen: list[str] = []

    def shape(text: str) -> str:
        seen.append(text)
        return text

    _pack(folder, shape=shape)

    assert seen == ["one\ntwo\n"]


def test_a_file_whose_shape_raises_a_value_error_is_left_out_as_not_python(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"bad.txt": "bad\n", "good.txt": "good\n"})

    def shape(text: str) -> str:
        if text.startswith("bad"):
            raise ValueError("cannot be handled")
        return text

    report = _pack(folder, shape=shape)

    assert report["files"] == ["good.txt"]
    assert report["skipped"] == {"bad.txt": NOT_PYTHON_REASON}


def test_the_marker_is_looked_for_in_the_text_that_the_shape_gave_and_not_in_the_text_of_the_file(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"hides.txt": "# >>> x\nkept\n", "brings.txt": "plain\n"})

    def shape(text: str) -> str:
        return text.replace("# >>> x\n", "") if "kept" in text else "# >>> y\n"

    report = _pack(folder, shape=shape)

    assert report["files"] == ["hides.txt"]
    assert report["skipped"] == {"brings.txt": MARKER_LINE_REASON}


def test_an_empty_line_can_stand_under_the_marker_line(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "empty.txt": ""})

    _pack(folder, blank_under_marker=True)

    assert _text(tmp_path / "batch.txt") == "# >>> a.txt\n\nx\n\n# >>> empty.txt\n"
