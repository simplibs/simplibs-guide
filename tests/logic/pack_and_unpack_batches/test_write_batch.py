from pathlib import Path
from collections.abc import Callable

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches import write_batch

PLAN = {"src/a.py": "print(1)", "src/pkg/py.typed": "", "docs/n.md": "text"}


def test_the_files_are_written_with_the_folders_they_need(tmp_path: Path) -> None:
    write_batch(tmp_path / "lib", PLAN)

    assert (tmp_path / "lib" / "src" / "a.py").read_bytes() == b"print(1)\n"
    assert (tmp_path / "lib" / "docs" / "n.md").read_bytes() == b"text\n"


def test_an_empty_content_makes_an_empty_file(tmp_path: Path) -> None:
    write_batch(tmp_path, PLAN)

    assert (tmp_path / "src" / "pkg" / "py.typed").read_bytes() == b""


def test_the_line_ends_of_the_content_stay_and_one_newline_is_added_at_the_end(tmp_path: Path) -> None:
    write_batch(tmp_path, {"a.txt": "one\r\ntwo\nthree"})

    assert (tmp_path / "a.txt").read_bytes() == b"one\r\ntwo\nthree\n"


def test_the_text_is_written_as_utf_8(tmp_path: Path) -> None:
    write_batch(tmp_path, {"a.txt": "příliš žluťoučký"})

    assert (tmp_path / "a.txt").read_bytes() == "příliš žluťoučký\n".encode("utf-8")


def test_the_report_of_a_first_writing(tmp_path: Path) -> None:
    report = write_batch(tmp_path / "lib", PLAN)

    assert report == {
        "folder": str((tmp_path / "lib").resolve()),
        "files": ["src/a.py", "src/pkg/py.typed", "docs/n.md"],
        "overwritten": [],
        "written": True,
    }


def test_a_file_that_exists_is_written_again_and_named_in_the_report(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "n.md").write_text("old", encoding="utf-8")

    report = write_batch(tmp_path, PLAN)

    assert report["overwritten"] == ["docs/n.md"]
    assert (tmp_path / "docs" / "n.md").read_bytes() == b"text\n"


def test_a_second_run_overwrites_every_file_and_changes_nothing_else(tmp_path: Path) -> None:
    write_batch(tmp_path, PLAN)

    report = write_batch(tmp_path, PLAN)

    assert report["overwritten"] == list(PLAN)
    assert (tmp_path / "src" / "a.py").read_bytes() == b"print(1)\n"


def test_a_preview_writes_nothing_and_says_what_would_be_overwritten(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "docs" / "n.md").write_text("old", encoding="utf-8")

    report = write_batch(tmp_path / "lib", PLAN, dry_run=True)
    other = write_batch(tmp_path, PLAN, dry_run=True)

    assert not (tmp_path / "lib").exists()
    assert report["written"] is False and report["overwritten"] == []
    assert other["overwritten"] == ["docs/n.md"]
    assert (tmp_path / "docs" / "n.md").read_bytes() == b"old"


def test_a_preview_and_a_real_run_report_the_same_files(tmp_path: Path) -> None:
    preview = write_batch(tmp_path, PLAN, dry_run=True)
    real = write_batch(tmp_path, PLAN)

    assert {**preview, "written": True} == real


def test_a_folder_that_does_not_exist_is_made(tmp_path: Path) -> None:
    write_batch(tmp_path / "a" / "b", {"x.txt": "x"})

    assert (tmp_path / "a" / "b" / "x.txt").is_file()


def test_a_relative_folder_is_resolved_where_the_caller_stands(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    report = write_batch(Path("lib"), {"x.txt": "x"})

    assert report["folder"] == str((tmp_path / "lib").resolve())
    assert (tmp_path / "lib" / "x.txt").is_file()


def test_an_empty_plan_writes_nothing(tmp_path: Path) -> None:
    report = write_batch(tmp_path, {})

    assert report == {"folder": str(tmp_path.resolve()), "files": [], "overwritten": [], "written": True}


def test_the_plan_is_not_changed(tmp_path: Path) -> None:
    plan = dict(PLAN)

    write_batch(tmp_path, plan)

    assert plan == PLAN


# ----------------------------------------------------------------------
# What the disk already holds
# ----------------------------------------------------------------------

def test_a_file_where_a_folder_is_needed_is_refused_and_nothing_is_written(tmp_path: Path) -> None:
    (tmp_path / "src").write_text("a file", encoding="utf-8")

    with pytest.raises(GuideError) as caught:
        write_batch(tmp_path, {"first.txt": "1", "src/a.py": "2"})

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert caught.value.value == "src/a.py"
    assert not (tmp_path / "first.txt").exists()


def test_a_folder_where_a_file_is_needed_is_refused_and_nothing_is_written(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()

    with pytest.raises(GuideError) as caught:
        write_batch(tmp_path, {"first.txt": "1", "docs": "2"})

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert caught.value.value == "docs"
    assert not (tmp_path / "first.txt").exists()


def test_a_folder_of_the_batch_that_is_a_file_is_refused(tmp_path: Path) -> None:
    file = tmp_path / "lib"
    file.write_text("a file", encoding="utf-8")

    with pytest.raises(GuideError) as caught:
        write_batch(file, {"a.txt": "1"})

    assert caught.value.error_name == "GUIDE_BATCH_WRITE_FAILED_ERROR"
    assert caught.value.value == str(file.resolve())
    assert caught.value.what == "The disk did not let the files be written: it is a file, but a folder is needed."


def test_a_preview_refuses_what_the_real_run_would_refuse(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()

    with pytest.raises(GuideError) as caught:
        write_batch(tmp_path, {"docs": "x"}, dry_run=True)

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"


def test_a_link_that_leads_out_of_the_folder_is_refused(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    outside = tmp_path / "outside"
    outside.mkdir()
    folder = tmp_path / "lib"
    folder.mkdir()
    symlink_or_skip(folder / "link", outside, directory=True)

    with pytest.raises(GuideError) as caught:
        write_batch(folder, {"link/escaped.txt": "x"})

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert not (outside / "escaped.txt").exists()


def test_a_link_that_stays_inside_the_folder_is_followed(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    folder = tmp_path / "lib"
    (folder / "real").mkdir(parents=True)
    symlink_or_skip(folder / "link", folder / "real", directory=True)

    write_batch(folder, {"link/x.txt": "x"})

    assert (folder / "real" / "x.txt").read_bytes() == b"x\n"


# ----------------------------------------------------------------------
# The disk refuses
# ----------------------------------------------------------------------

def test_a_refused_write_is_a_guide_error_that_names_the_path_and_the_reason(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(self: Path, data: bytes) -> int:
        raise PermissionError(13, "Permission denied", str(self))

    monkeypatch.setattr(Path, "write_bytes", refuse)

    with pytest.raises(GuideError) as caught:
        write_batch(tmp_path, PLAN)

    assert caught.value.error_name == "GUIDE_BATCH_WRITE_FAILED_ERROR"
    assert caught.value.value == str(tmp_path.resolve() / "src" / "a.py")
    assert caught.value.what == "The disk did not let the files be written: Permission denied."


def test_a_refused_folder_is_a_guide_error_too(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(self: Path, *args: object, **kwargs: object) -> None:
        raise OSError(28, "No space left on device", str(self))

    monkeypatch.setattr(Path, "mkdir", refuse)

    with pytest.raises(GuideError) as caught:
        write_batch(tmp_path, PLAN)

    assert caught.value.error_name == "GUIDE_BATCH_WRITE_FAILED_ERROR"
    assert caught.value.value == str(tmp_path.resolve() / "src")
    assert "No space left on device" in caught.value.what


def test_an_error_that_names_no_path_is_shown_with_the_folder_and_its_own_text(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(self: Path, data: bytes) -> int:
        raise OSError("something odd")

    monkeypatch.setattr(Path, "write_bytes", refuse)

    with pytest.raises(GuideError) as caught:
        write_batch(tmp_path, PLAN)

    assert caught.value.value == str(tmp_path.resolve())
    assert caught.value.what == "The disk did not let the files be written: something odd."


def test_what_was_written_before_a_refusal_stays_and_the_next_run_writes_the_whole_batch(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    original = Path.write_bytes

    def refuse_the_second(self: Path, data: bytes) -> int:
        if self.name == "second.txt":
            raise PermissionError(13, "Permission denied", str(self))
        return original(self, data)

    plan = {"first.txt": "1", "second.txt": "2", "third.txt": "3"}
    with monkeypatch.context() as patch:
        patch.setattr(Path, "write_bytes", refuse_the_second)
        with pytest.raises(GuideError):
            write_batch(tmp_path, plan)

    assert (tmp_path / "first.txt").read_bytes() == b"1\n"
    assert not (tmp_path / "third.txt").exists()

    report = write_batch(tmp_path, plan)

    assert report["overwritten"] == ["first.txt"]
    assert (tmp_path / "third.txt").read_bytes() == b"3\n"
