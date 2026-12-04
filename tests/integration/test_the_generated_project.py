import os
import re
import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

from simplibs.guide.logic.scaffold_library import scaffold_library

# The skeleton is red by design: its lists are TODO and its package has no code yet, so a few of its own tests fail until they are filled in.
# So the tests below do not ask whether the project passes; they ask whether a backup folder `_old` changes anything in what pytest does.


def _make_project(tmp_path: Path) -> Path:
    project = tmp_path / "simplibs-demo"
    scaffold_library(project, year=2026)
    return project


def _pytest(project: Path, *arguments: str) -> subprocess.CompletedProcess[str]:
    # The run of the skeleton must not inherit what the run of the library has set: the options of pytest, and the variables that
    # pytest-cov gives to its subprocesses (they would make the skeleton write into the data of the coverage of the library).
    environment = {
        key: value
        for key, value in os.environ.items()
        if key not in {"PYTEST_ADDOPTS", "PYTEST_PLUGINS"} and not key.startswith(("COV_CORE_", "COVERAGE_"))
    }
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    return subprocess.run(
        [sys.executable, "-m", "pytest", "-o", "addopts=", "-p", "no:cacheprovider", "-q", *arguments],
        cwd=project,
        env=environment,
        capture_output=True,
        text=True,
        timeout=180,
    )


def _failed(result: subprocess.CompletedProcess[str]) -> list[str]:
    """The tests that failed, as pytest names them in its short summary (`FAILED tests/test_x.py::test_y - reason`)."""
    return sorted(line.split(" - ")[0] for line in result.stdout.splitlines() if line.startswith("FAILED "))


def _counts(result: subprocess.CompletedProcess[str]) -> dict[str, int]:
    """The numbers of the last line (`3 failed, 7 passed, 1 skipped in 0.1s`)."""
    last = [line for line in result.stdout.splitlines() if line.strip()][-1]
    return {word: int(number) for number, word in re.findall(r"(\d+) (passed|failed|skipped|error|errors|xfailed|xpassed)", last)}


def _add_a_backup_folder(project: Path) -> None:
    """An old copy of a source file and of a test that would break the run if it were taken for a live one."""
    old_source = project / "src" / "simplibs" / "demo" / "_old"
    old_source.mkdir()
    (old_source / "stale.py").write_text("x = 1\n", encoding="utf-8")
    old_tests = project / "tests" / "_old"
    old_tests.mkdir()
    (old_tests / "test_stale.py").write_text("def test_stale():\n    assert False, 'a test of a backup was collected'\n", encoding="utf-8")


# ---------------------------------------------------------------- what the skeleton says about the folder


def test_the_skeleton_tells_pytest_not_to_go_into_a_backup_folder(tmp_path: Path) -> None:
    project = _make_project(tmp_path)

    settings = tomllib.loads((project / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["pytest"]["ini_options"]

    assert settings["norecursedirs"] == ["_old"]
    assert settings["testpaths"] == ["tests"]
    assert settings["pythonpath"] == ["src"]


def test_the_test_of_the_architecture_leaves_a_backup_folder_out_of_both_walks(tmp_path: Path) -> None:
    project = _make_project(tmp_path)
    text = (project / "tests" / "test_architecture.py").read_text(encoding="utf-8")

    assert '"_old" not in path.relative_to(PACKAGE).parts' in text
    assert '"_old" not in path.relative_to(TESTS).parts' in text


# ---------------------------------------------------------------- definition files in the test of the architecture


NOTES_TEST = "tests/test_architecture.py::test_every_file_ends_with_its_design_notes"


def _add_a_definition_file(project: Path, text: str) -> None:
    folder = project / "src" / "simplibs" / "demo" / "consts"
    folder.mkdir(exist_ok=True)
    (folder / "limit.py").write_text(text, encoding="utf-8")


def _list_the_definition_files(project: Path) -> None:
    path = project / "tests" / "test_architecture.py"
    text = path.read_text(encoding="utf-8")
    assert "DEFINITION_FILES: list[str] = []" in text
    path.write_text(text.replace("DEFINITION_FILES: list[str] = []", 'DEFINITION_FILES: list[str] = ["consts/*.py"]'), encoding="utf-8")


def test_a_file_without_the_notes_is_reported_when_it_is_not_a_definition_file(tmp_path: Path) -> None:
    project = _make_project(tmp_path)
    _add_a_definition_file(project, "limit = 1\n")

    result = _pytest(project, NOTES_TEST)

    assert _failed(result) == [f"FAILED {NOTES_TEST}"], result.stdout + result.stderr
    assert "consts/limit.py" in result.stdout


def test_a_file_without_the_notes_passes_when_the_list_names_it(tmp_path: Path) -> None:
    project = _make_project(tmp_path)
    _add_a_definition_file(project, "limit = 1\n")
    _list_the_definition_files(project)

    result = _pytest(project, NOTES_TEST)

    assert _failed(result) == [], result.stdout + result.stderr
    assert _counts(result) == {"passed": 1}, result.stdout + result.stderr


def test_a_definition_file_that_has_the_notes_must_keep_them_last(tmp_path: Path) -> None:
    project = _make_project(tmp_path)
    _add_a_definition_file(project, '_DESIGN_NOTES = "a note"\nlimit = 1\n')
    _list_the_definition_files(project)

    result = _pytest(project, NOTES_TEST)

    assert _failed(result) == [f"FAILED {NOTES_TEST}"], result.stdout + result.stderr
    assert "the notes are not the last statement" in result.stdout


# ---------------------------------------------------------------- what pytest really does in the skeleton


def test_pytest_collects_no_test_of_a_backup_folder(tmp_path: Path) -> None:
    project = _make_project(tmp_path)
    _add_a_backup_folder(project)
    (project / "tests" / "test_old_in_the_name_only.py").write_text("def test_it_is_a_live_test():\n    assert True\n", encoding="utf-8")

    result = _pytest(project, "--collect-only")
    collected = [line for line in result.stdout.splitlines() if "::" in line]

    assert collected, result.stdout + result.stderr
    assert not [line for line in collected if "/_old/" in line or "\\_old\\" in line], collected
    assert any("test_it_is_a_live_test" in line for line in collected), "a test of a file that only has `old` in its name is a live test"


def test_a_backup_folder_changes_nothing_in_what_the_tests_of_the_skeleton_do(tmp_path: Path) -> None:
    project = _make_project(tmp_path)
    before = _pytest(project)
    _add_a_backup_folder(project)

    after = _pytest(project)

    assert _failed(after) == _failed(before), after.stdout + after.stderr
    assert _counts(after) == _counts(before), after.stdout + after.stderr
