import importlib
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.scaffold_library import scaffold_library


scaffold_library_module = importlib.import_module("simplibs.guide.logic.scaffold_library.scaffold_library")


class FixedDate:
    year = 2031

    @classmethod
    def today(cls) -> "FixedDate":
        return cls()


def test_the_library_is_made_in_the_folder_and_named_after_it(tmp_path: Path, small_templates: Path) -> None:
    folder = tmp_path / "simplibs-demo-lib"

    report = scaffold_library(folder, year=2026, templates_root=small_templates)

    assert (folder / "src" / "simplibs" / "demo_lib" / "mod.py").read_bytes() == b"name=demo-lib import=demo_lib upper=DEMO_LIB year=2026\n"
    assert report == {
        "folders": ["docs", "__DOC__/DEMO_LIB"],
        "created": ["copy.bin", "src/simplibs/demo_lib/mod.py", "docs/demo-lib.md", "empty.txt"],
        "overwritten": [],
        "skipped": [],
    }


def test_the_current_folder_is_named_by_the_folder_it_stands_for(tmp_path: Path, small_templates: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = tmp_path / "simplibs-here"
    folder.mkdir()
    monkeypatch.chdir(folder)

    scaffold_library(Path("."), year=2026, templates_root=small_templates)

    assert (folder / "src" / "simplibs" / "here" / "mod.py").is_file()


def test_a_path_with_up_steps_is_resolved_before_the_name_is_taken(tmp_path: Path, small_templates: Path) -> None:
    (tmp_path / "other").mkdir()

    scaffold_library(tmp_path / "other" / ".." / "simplibs-demo", year=2026, templates_root=small_templates)

    assert (tmp_path / "simplibs-demo" / "src" / "simplibs" / "demo" / "mod.py").is_file()


def test_the_year_is_the_current_one_when_none_is_given(tmp_path: Path, small_templates: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(scaffold_library_module, "date", FixedDate)

    scaffold_library(tmp_path / "simplibs-demo", templates_root=small_templates)

    assert (tmp_path / "simplibs-demo" / "src" / "simplibs" / "demo" / "mod.py").read_bytes().endswith(b"year=2031\n")


def test_a_year_that_is_given_wins_over_the_current_one(tmp_path: Path, small_templates: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(scaffold_library_module, "date", FixedDate)

    scaffold_library(tmp_path / "simplibs-demo", year=2020, templates_root=small_templates)

    assert (tmp_path / "simplibs-demo" / "src" / "simplibs" / "demo" / "mod.py").read_bytes().endswith(b"year=2020\n")


def test_a_file_that_exists_is_skipped_by_default(tmp_path: Path, small_templates: Path) -> None:
    folder = tmp_path / "simplibs-demo"
    folder.mkdir()
    (folder / "empty.txt").write_bytes(b"mine")

    report = scaffold_library(folder, year=2026, templates_root=small_templates)

    assert (folder / "empty.txt").read_bytes() == b"mine"
    assert report["skipped"] == ["empty.txt"]


def test_force_overwrites_the_files_that_exist(tmp_path: Path, small_templates: Path) -> None:
    folder = tmp_path / "simplibs-demo"
    folder.mkdir()
    (folder / "empty.txt").write_bytes(b"mine")

    report = scaffold_library(folder, force=True, year=2026, templates_root=small_templates)

    assert (folder / "empty.txt").read_bytes() == b""
    assert report["overwritten"] == ["empty.txt"]


def test_a_dry_run_writes_nothing_and_reports_what_would_be_made(tmp_path: Path, small_templates: Path) -> None:
    folder = tmp_path / "simplibs-demo"

    report = scaffold_library(folder, dry_run=True, year=2026, templates_root=small_templates)

    assert not folder.exists()
    assert report["created"] == ["copy.bin", "src/simplibs/demo/mod.py", "docs/demo.md", "empty.txt"]


def test_a_name_that_is_not_valid_stops_before_anything_is_made(tmp_path: Path, small_templates: Path) -> None:
    folder = tmp_path / "not-a-library"

    with pytest.raises(GuideError) as caught:
        scaffold_library(folder, year=2026, templates_root=small_templates)

    assert caught.value.error_name == "GUIDE_NAMES_MISSING_PREFIX_ERROR"
    assert not folder.exists()


def test_a_folder_of_the_library_that_is_a_file_is_refused(tmp_path: Path, small_templates: Path) -> None:
    folder = tmp_path / "simplibs-demo"
    folder.write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        scaffold_library(folder, year=2026, templates_root=small_templates)

    assert caught.value.error_name == "GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR"


def test_everything_after_the_folder_is_keyword_only(tmp_path: Path, small_templates: Path) -> None:
    with pytest.raises(TypeError):
        scaffold_library(tmp_path / "simplibs-demo", True)  # type: ignore[misc]


def test_with_the_templates_of_the_package_a_library_is_made_and_a_second_run_changes_nothing(tmp_path: Path) -> None:
    folder = tmp_path / "simplibs-demo-lib"

    first = scaffold_library(folder, year=2026)
    second = scaffold_library(folder, year=2026)

    assert ".gitignore" in first["created"]
    assert "pyproject.toml" in first["created"]
    assert first["skipped"] == [] and first["overwritten"] == []
    assert second["created"] == [] and second["overwritten"] == []
    assert second["skipped"] == first["created"]
