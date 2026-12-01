from collections import Counter
from pathlib import Path

import pytest

import simplibs.guide
from simplibs.guide.logic.check_library import check_library
from simplibs.guide.logic.load_manifest import load_manifest
from simplibs.guide.logic.scaffold_library import scaffold_library

TEMPLATES = Path(simplibs.guide.__file__).parent / "templates"
TOOLS = {
    "__DOC__/_tools/_create_files.py",
    "__DOC__/_tools/_create_files_batch.txt",
    "__DOC__/_tools/_create_code_zip.py",
    "__DOC__/_tools/_fix_line_endings.py",
    "__DOC__/_tools/_create_batch.py",
    "__DOC__/_tools/_create_bare_batch.py",
}
# What a fresh skeleton still says: the work that the person has to do. Nothing else may be wrong with it.
UNFINISHED = {"todo-left", "comment-left", "placeholder-left"}


def _make_library(tmp_path: Path) -> Path:
    folder = tmp_path / "simplibs-demo"
    scaffold_library(folder, year=2026)
    return folder


def _files(folder: Path) -> set[str]:
    return {path.relative_to(folder).as_posix() for path in folder.rglob("*") if path.is_file() and "__pycache__" not in path.parts}


# ---------------------------------------------------------------- the manifest


def test_the_manifest_has_seventeen_templates() -> None:
    assert len(load_manifest()["templates"]) == 17


def test_the_templates_of_the_manifest_are_of_four_kinds() -> None:
    kinds = Counter(entry["kind"] for entry in load_manifest()["templates"])

    assert kinds == {"copy": 9, "fill": 6, "tokens": 1, "empty": 1}


def test_six_templates_are_tools_for_the_doc_folder_and_every_one_of_them_is_copied_as_it_is() -> None:
    tools = {entry["target"]: entry["kind"] for entry in load_manifest()["templates"] if entry["target"].startswith("__DOC__/_tools/")}

    assert set(tools) == TOOLS
    assert set(tools.values()) == {"copy"}


def test_the_batch_that_the_script_reads_by_default_is_a_template_that_is_copied_as_it_is() -> None:
    batches = [entry for entry in load_manifest()["templates"] if entry["target"] == "__DOC__/_tools/_create_files_batch.txt"]

    assert [(entry["source"], entry["kind"]) for entry in batches] == [("scripts/create_files_batch.txt.tmpl", "copy")]


def test_the_generator_makes_two_folders_by_itself() -> None:
    assert load_manifest()["folders"] == ["docs", "__DOC__/_tools"]


# ---------------------------------------------------------------- the skeleton that `new` makes


def test_new_makes_seventeen_files_and_overwrites_and_skips_none(tmp_path: Path) -> None:
    folder = tmp_path / "simplibs-demo"

    report = scaffold_library(folder, year=2026)

    assert len(report["created"]) == 17
    assert report["overwritten"] == []
    assert report["skipped"] == []
    assert report["folders"] == ["docs", "__DOC__/_tools"]


def test_the_files_on_the_disk_are_exactly_the_files_of_the_report(tmp_path: Path) -> None:
    folder = tmp_path / "simplibs-demo"

    report = scaffold_library(folder, year=2026)

    assert _files(folder) == set(report["created"])


def test_the_folders_that_hold_no_file_of_the_manifest_exist_and_are_empty(tmp_path: Path) -> None:
    folder = _make_library(tmp_path)

    assert (folder / "docs").is_dir()
    assert list((folder / "docs").iterdir()) == []


def test_the_package_is_named_after_the_folder(tmp_path: Path) -> None:
    folder = _make_library(tmp_path)

    assert (folder / "src" / "simplibs" / "demo" / "__init__.py").is_file()
    assert (folder / "src" / "simplibs" / "demo" / "py.typed").is_file()


def test_the_tools_are_copied_byte_for_byte(tmp_path: Path) -> None:
    folder = _make_library(tmp_path)

    for entry in load_manifest()["templates"]:
        if entry["target"] in TOOLS:
            assert (folder / entry["target"]).read_bytes() == (TEMPLATES / entry["source"]).read_bytes(), entry["target"]


def test_a_second_run_makes_nothing_new_and_overwrites_what_the_first_made(tmp_path: Path) -> None:
    folder = tmp_path / "simplibs-demo"
    first = scaffold_library(folder, year=2026)

    second = scaffold_library(folder, year=2026)

    assert second["created"] == []
    assert sorted(second["overwritten"] + second["skipped"]) == sorted(first["created"])


# ---------------------------------------------------------------- what the check says about it


def test_the_skeleton_passes_the_check_except_for_the_work_that_is_left(tmp_path: Path) -> None:
    folder = _make_library(tmp_path)

    findings = check_library(folder)

    assert findings, "a fresh skeleton is not finished: it must say so"
    assert {finding["check"] for finding in findings} <= UNFINISHED
    assert "todo-left" in {finding["check"] for finding in findings}


def test_the_tools_in_the_doc_folder_are_not_looked_at_by_the_check(tmp_path: Path) -> None:
    folder = _make_library(tmp_path)

    findings = check_library(folder)

    assert not [finding for finding in findings if finding["path"].startswith("__DOC__/")]


@pytest.mark.parametrize("where", ["_old", "src/simplibs/demo/_old", "tests/_old"])
def test_a_backup_folder_changes_nothing_in_what_the_check_says(tmp_path: Path, where: str) -> None:
    folder = _make_library(tmp_path)
    before = [finding["id"] for finding in check_library(folder)]
    backup = folder / where
    backup.mkdir(parents=True)
    (backup / "stale.py").write_text("# TODO(simplibs): a note in an old copy\nx = 1  # a comment\n", encoding="utf-8")

    after = [finding["id"] for finding in check_library(folder)]

    assert after == before
