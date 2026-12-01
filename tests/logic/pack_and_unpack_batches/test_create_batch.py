from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches import create_batch


def _make(folder: Path, files: dict[str, str | bytes]) -> Path:
    for relative, content in files.items():
        path = folder / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content if isinstance(content, bytes) else content.encode("utf-8"))
    return folder


def _text(path: Path) -> str:
    return path.read_bytes().decode("utf-8")


def test_every_text_file_is_packed_whole_with_its_comments_and_docstrings(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.py": '# a comment\n"""A docstring."""\nx = 1\n', "b.md": "# Heading\n"})

    create_batch(folder, output=tmp_path / "out.txt")

    assert _text(tmp_path / "out.txt") == '# >>> a.py\n# a comment\n"""A docstring."""\nx = 1\n\n# >>> b.md\n# Heading\n'


def test_no_empty_line_stands_under_the_marker_line(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    create_batch(folder, output=tmp_path / "out.txt")

    assert _text(tmp_path / "out.txt") == "# >>> a.txt\nx\n"


def test_the_default_batch_is_named_after_the_folder_with_batch_txt_and_lies_in_the_current_folder(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    folder = _make(tmp_path / "work" / "mylib", {"a.txt": "x\n"})
    here = tmp_path / "here"
    here.mkdir()
    monkeypatch.chdir(here)

    report = create_batch(folder)

    assert report["output"] == str((here / "mylib_batch.txt").resolve())
    assert (here / "mylib_batch.txt").is_file()


def test_the_report_says_what_was_done(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.txt": "y\n", "c.bin": b"\x00"})

    report = create_batch(folder, output=tmp_path / "out.txt")

    assert report == {
        "folder": str(folder.resolve()),
        "output": str((tmp_path / "out.txt").resolve()),
        "files": ["a.txt", "sub/b.txt"],
        "skipped": {"c.bin": "not UTF-8 text"},
        "written": True,
        "size_kb": 1,
    }


def test_a_preview_writes_nothing(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})

    report = create_batch(folder, output=tmp_path / "out.txt", dry_run=True)

    assert report["files"] == ["a.txt"]
    assert report["written"] is False
    assert not (tmp_path / "out.txt").exists()


def test_the_depth_is_passed_on(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n", "sub/b.txt": "y\n"})

    report = create_batch(folder, output=tmp_path / "out.txt", max_depth=0)

    assert report["files"] == ["a.txt"]


def test_the_batch_that_is_given_is_the_batch_that_is_written(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.txt": "x\n"})
    output = tmp_path / "somewhere" / "my.txt"

    create_batch(folder, output=output)

    assert output.is_file()


@pytest.mark.parametrize(
    ("options", "error_name"),
    [
        pytest.param({}, "GUIDE_BATCH_FOLDER_MISSING_ERROR", id="a-folder-that-does-not-exist"),
    ],
)
def test_the_errors_of_the_packing_come_through(tmp_path: Path, options: dict[str, object], error_name: str) -> None:
    with pytest.raises(GuideError) as caught:
        create_batch(tmp_path / "nowhere", **options)  # type: ignore[arg-type]

    assert caught.value.error_name == error_name


def test_a_folder_with_nothing_to_pack_raises(tmp_path: Path) -> None:
    folder = _make(tmp_path / "lib", {"a.bin": b"\x00"})

    with pytest.raises(GuideError) as caught:
        create_batch(folder, output=tmp_path / "out.txt")

    assert caught.value.error_name == "GUIDE_BATCH_NOTHING_TO_PACK_ERROR"
