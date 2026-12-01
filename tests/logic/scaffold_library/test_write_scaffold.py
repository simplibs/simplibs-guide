from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.scaffold_library import ScaffoldPlan, write_scaffold


PLAN: ScaffoldPlan = {
    "folders": ["docs", "__DOC__/_tools"],
    "files": {
        "LICENSE": b"license\n",
        "src/simplibs/demo/__init__.py": b"",
        "docs/guide.md": b"line one\r\nline two\n\xff\xfe",
    },
}


def snapshot(root: Path) -> dict[str, bytes | None]:
    return {path.relative_to(root).as_posix(): (path.read_bytes() if path.is_file() else None) for path in sorted(root.rglob("*"))}


def test_the_files_and_the_folders_are_written(tmp_path: Path) -> None:
    write_scaffold(tmp_path, PLAN)

    assert snapshot(tmp_path) == {
        "LICENSE": b"license\n",
        "src": None,
        "src/simplibs": None,
        "src/simplibs/demo": None,
        "src/simplibs/demo/__init__.py": b"",
        "docs": None,
        "docs/guide.md": b"line one\r\nline two\n\xff\xfe",
        "__DOC__": None,
        "__DOC__/_tools": None,
    }


def test_the_report_lists_what_was_made_in_the_order_of_the_plan(tmp_path: Path) -> None:
    assert write_scaffold(tmp_path, PLAN) == {
        "folders": ["docs", "__DOC__/_tools"],
        "created": ["LICENSE", "src/simplibs/demo/__init__.py", "docs/guide.md"],
        "overwritten": [],
        "skipped": [],
    }


def test_the_bytes_are_written_as_they_are_so_the_line_ends_survive(tmp_path: Path) -> None:
    write_scaffold(tmp_path, {"folders": [], "files": {"a.txt": b"a\r\nb\nc\r\n"}})

    assert (tmp_path / "a.txt").read_bytes() == b"a\r\nb\nc\r\n"


def test_a_folder_that_does_not_exist_is_made_with_its_parents(tmp_path: Path) -> None:
    root = tmp_path / "work" / "simplibs-demo"

    write_scaffold(root, PLAN)

    assert (root / "LICENSE").is_file()


def test_an_empty_plan_writes_nothing_and_reports_nothing(tmp_path: Path) -> None:
    assert write_scaffold(tmp_path, {"folders": [], "files": {}}) == {"folders": [], "created": [], "overwritten": [], "skipped": []}
    assert snapshot(tmp_path) == {}


def test_a_file_that_exists_is_skipped_and_left_as_it_is(tmp_path: Path) -> None:
    (tmp_path / "LICENSE").write_bytes(b"mine")

    report = write_scaffold(tmp_path, PLAN)

    assert (tmp_path / "LICENSE").read_bytes() == b"mine"
    assert report["skipped"] == ["LICENSE"]
    assert report["created"] == ["src/simplibs/demo/__init__.py", "docs/guide.md"]
    assert report["overwritten"] == []


def test_a_folder_that_exists_is_not_reported_as_made(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()

    report = write_scaffold(tmp_path, PLAN)

    assert report["folders"] == ["__DOC__/_tools"]


def test_with_force_a_file_that_exists_is_overwritten_and_named_in_the_report(tmp_path: Path) -> None:
    (tmp_path / "LICENSE").write_bytes(b"mine")

    report = write_scaffold(tmp_path, PLAN, force=True)

    assert (tmp_path / "LICENSE").read_bytes() == b"license\n"
    assert report["overwritten"] == ["LICENSE"]
    assert report["skipped"] == []
    assert report["created"] == ["src/simplibs/demo/__init__.py", "docs/guide.md"]


def test_a_second_run_changes_nothing_and_skips_every_file(tmp_path: Path) -> None:
    write_scaffold(tmp_path, PLAN)
    before = snapshot(tmp_path)

    report = write_scaffold(tmp_path, PLAN)

    assert snapshot(tmp_path) == before
    assert report == {"folders": [], "created": [], "overwritten": [], "skipped": ["LICENSE", "src/simplibs/demo/__init__.py", "docs/guide.md"]}


def test_an_empty_file_that_exists_counts_as_existing(tmp_path: Path) -> None:
    (tmp_path / "LICENSE").write_bytes(b"")

    assert write_scaffold(tmp_path, {"folders": [], "files": {"LICENSE": b"x"}})["skipped"] == ["LICENSE"]


def test_a_dry_run_writes_nothing_not_even_the_folder_of_the_library(tmp_path: Path) -> None:
    root = tmp_path / "simplibs-demo"

    write_scaffold(root, PLAN, dry_run=True)

    assert not root.exists()


def test_a_dry_run_reports_what_the_real_run_does(tmp_path: Path) -> None:
    (tmp_path / "dry").mkdir()
    (tmp_path / "real").mkdir()
    for root in (tmp_path / "dry", tmp_path / "real"):
        (root / "LICENSE").write_bytes(b"mine")
        (root / "docs").mkdir()

    dry = write_scaffold(tmp_path / "dry", PLAN, dry_run=True)
    real = write_scaffold(tmp_path / "real", PLAN)

    assert dry == real


def test_a_dry_run_with_force_reports_the_overwriting_and_changes_nothing(tmp_path: Path) -> None:
    (tmp_path / "LICENSE").write_bytes(b"mine")

    report = write_scaffold(tmp_path, PLAN, force=True, dry_run=True)

    assert report["overwritten"] == ["LICENSE"]
    assert snapshot(tmp_path) == {"LICENSE": b"mine"}


def test_force_and_dry_run_are_keyword_only(tmp_path: Path) -> None:
    with pytest.raises(TypeError):
        write_scaffold(tmp_path, PLAN, True)  # type: ignore[misc]


def test_a_path_that_clashes_stops_everything_before_a_single_file_is_written(tmp_path: Path) -> None:
    (tmp_path / "docs").write_bytes(b"a file where a folder belongs")

    with pytest.raises(GuideError) as caught:
        write_scaffold(tmp_path, PLAN)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR"
    assert snapshot(tmp_path) == {"docs": b"a file where a folder belongs"}


def test_a_folder_of_the_library_that_is_a_file_is_refused_with_a_dry_run_too(tmp_path: Path) -> None:
    root = tmp_path / "simplibs-demo"
    root.write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        write_scaffold(root, PLAN, dry_run=True)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR"


def test_the_plan_is_not_changed(tmp_path: Path) -> None:
    plan: ScaffoldPlan = {"folders": ["docs"], "files": {"a.txt": b"a"}}

    write_scaffold(tmp_path, plan)

    assert plan == {"folders": ["docs"], "files": {"a.txt": b"a"}}


def test_a_refused_write_is_a_guide_error_that_names_the_path_and_the_reason(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(self: Path, data: bytes) -> int:
        raise PermissionError(13, "Permission denied", str(self))

    monkeypatch.setattr(Path, "write_bytes", refuse)

    with pytest.raises(GuideError) as caught:
        write_scaffold(tmp_path, PLAN)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_WRITE_FAILED_ERROR"
    assert caught.value.value == str(tmp_path / "LICENSE")
    assert caught.value.what == "The disk did not let the library be written: Permission denied."


def test_a_refused_folder_is_a_guide_error_too(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(self: Path, *args: object, **kwargs: object) -> None:
        raise OSError(28, "No space left on device", str(self))

    monkeypatch.setattr(Path, "mkdir", refuse)

    with pytest.raises(GuideError) as caught:
        write_scaffold(tmp_path, PLAN)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_WRITE_FAILED_ERROR"
    assert caught.value.value == str(tmp_path / "docs")
    assert "No space left on device" in caught.value.what


def test_an_error_that_names_no_path_is_shown_with_the_folder_of_the_library_and_its_own_text(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def refuse(self: Path, data: bytes) -> int:
        raise OSError("something odd")

    monkeypatch.setattr(Path, "write_bytes", refuse)

    with pytest.raises(GuideError) as caught:
        write_scaffold(tmp_path, PLAN)

    assert caught.value.value == str(tmp_path)
    assert caught.value.what == "The disk did not let the library be written: something odd."


def test_what_was_written_before_a_refusal_stays_and_the_next_run_goes_on_from_there(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    original = Path.write_bytes

    def refuse_the_second(self: Path, data: bytes) -> int:
        if self.name == "__init__.py":
            raise PermissionError(13, "Permission denied", str(self))
        return original(self, data)

    with monkeypatch.context() as patch:
        patch.setattr(Path, "write_bytes", refuse_the_second)
        with pytest.raises(GuideError):
            write_scaffold(tmp_path, PLAN)

    assert (tmp_path / "LICENSE").read_bytes() == b"license\n"
    assert not (tmp_path / "docs" / "guide.md").exists()

    report = write_scaffold(tmp_path, PLAN)

    assert report["skipped"] == ["LICENSE"]
    assert report["created"] == ["src/simplibs/demo/__init__.py", "docs/guide.md"]
