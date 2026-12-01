from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.scaffold_library import ScaffoldPlan
from simplibs.guide.logic.scaffold_library._validations import validate_no_target_conflicts


PLAN: ScaffoldPlan = {
    "folders": ["docs", "__DOC__/_tools"],
    "files": {"LICENSE": b"l", "src/simplibs/demo/__init__.py": b"", "docs/guide.md": b"g"},
}


def snapshot(root: Path) -> list[str]:
    return sorted(path.relative_to(root).as_posix() for path in root.rglob("*"))


def test_a_folder_that_does_not_exist_passes_and_nothing_is_returned(tmp_path: Path) -> None:
    assert validate_no_target_conflicts(tmp_path / "simplibs-demo", PLAN) is None


def test_an_empty_folder_passes(tmp_path: Path) -> None:
    assert validate_no_target_conflicts(tmp_path, PLAN) is None


def test_a_folder_that_already_holds_the_same_kinds_passes(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "__DOC__" / "_tools").mkdir(parents=True)
    (tmp_path / "src" / "simplibs" / "demo").mkdir(parents=True)
    (tmp_path / "LICENSE").write_bytes(b"mine")
    (tmp_path / "docs" / "guide.md").write_bytes(b"mine")

    assert validate_no_target_conflicts(tmp_path, PLAN) is None


def test_an_empty_plan_passes_even_where_a_file_stands(tmp_path: Path) -> None:
    (tmp_path / "docs").write_bytes(b"a file")

    assert validate_no_target_conflicts(tmp_path, {"folders": [], "files": {}}) is None


def test_the_folder_of_the_library_that_is_a_file_is_refused(tmp_path: Path) -> None:
    root = tmp_path / "simplibs-demo"
    root.write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(root, PLAN)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR"
    assert caught.value.value == str(root)
    assert "it is a file, but a folder is needed" in caught.value.what


def test_the_folder_of_the_library_that_is_a_file_is_refused_even_for_an_empty_plan(tmp_path: Path) -> None:
    root = tmp_path / "simplibs-demo"
    root.write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(root, {"folders": [], "files": {}})

    assert caught.value.value == str(root)


def test_a_file_in_the_place_of_a_folder_above_a_file_is_refused(tmp_path: Path) -> None:
    (tmp_path / "src").write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(tmp_path, PLAN)

    assert caught.value.value == str(tmp_path / "src")
    assert "it is a file, but a folder is needed" in caught.value.what


def test_a_file_in_the_place_of_a_folder_deeper_in_the_path_is_refused(tmp_path: Path) -> None:
    (tmp_path / "src").mkdir()
    (tmp_path / "src" / "simplibs").write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(tmp_path, PLAN)

    assert caught.value.value == str(tmp_path / "src" / "simplibs")


def test_a_file_in_the_place_of_a_folder_above_a_folder_is_refused(tmp_path: Path) -> None:
    (tmp_path / "__DOC__").write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(tmp_path, PLAN)

    assert caught.value.value == str(tmp_path / "__DOC__")


def test_a_file_in_the_place_of_a_folder_of_the_plan_is_refused(tmp_path: Path) -> None:
    (tmp_path / "docs").write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(tmp_path, {"folders": ["docs"], "files": {}})

    assert caught.value.value == str(tmp_path / "docs")
    assert "it is a file, but a folder is needed" in caught.value.what


def test_a_folder_in_the_place_of_a_file_of_the_plan_is_refused(tmp_path: Path) -> None:
    (tmp_path / "LICENSE").mkdir()

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(tmp_path, PLAN)

    assert caught.value.value == str(tmp_path / "LICENSE")
    assert "it is a folder, but a file is needed" in caught.value.what


def test_a_folder_in_the_place_of_a_file_deeper_in_the_tree_is_refused(tmp_path: Path) -> None:
    (tmp_path / "docs" / "guide.md").mkdir(parents=True)

    with pytest.raises(GuideError) as caught:
        validate_no_target_conflicts(tmp_path, PLAN)

    assert caught.value.value == str(tmp_path / "docs" / "guide.md")


def test_nothing_on_the_disk_is_changed_by_the_check(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()
    (tmp_path / "LICENSE").write_bytes(b"mine")
    before = snapshot(tmp_path)

    validate_no_target_conflicts(tmp_path, PLAN)

    assert snapshot(tmp_path) == before
    assert (tmp_path / "LICENSE").read_bytes() == b"mine"
