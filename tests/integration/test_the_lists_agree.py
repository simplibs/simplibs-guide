import fnmatch
from pathlib import Path

import pytest

import simplibs.guide
from simplibs.guide.logic.archive_library._helpers._constants import (
    EXCLUDED_FILE_PATTERNS,
    EXCLUDED_FOLDER_PATTERNS,
    EXCLUDED_FOLDERS,
    EXCLUDED_ROOT_FILE_PATTERNS,
    EXCLUDED_ROOT_FILES,
    EXCLUDED_ROOT_FOLDERS,
)
from simplibs.guide.logic.check_library._helpers.repository._constants import (
    IGNORED_FOLDERS,
    IGNORED_ROOT_FOLDERS,
)
from simplibs.guide.logic.check_library._helpers._commons._constants import (
    WORKING_ROOT_FILE_PATTERNS,
    WORKING_ROOT_FILES,
)
from simplibs.guide.logic.load_manifest import load_manifest

GITIGNORE = Path(simplibs.guide.__file__).parent / "templates" / "files" / ".gitignore.tmpl"

# What the library leaves out and `.gitignore` does not name, on purpose. Every other difference is a mistake.
INTENDED_DIFFERENCES = {
    # Git leaves its own folder out by itself, so `.gitignore` never names it; a zip or a batch must not hold it.
    "folders": {".git"},
}

TRIAL_FILE = "_create_files_test.txt"  # made by the script `_create_files.py`, so it is in no template of the manifest


def _classify() -> dict[str, set[str]]:
    """The lines of `.gitignore.tmpl` sorted by what they say: the way `git` reads them, as far as the library needs."""
    lines = [line.strip() for line in GITIGNORE.read_text(encoding="utf-8").splitlines()]
    groups: dict[str, set[str]] = {
        "folders": set(),
        "folder_patterns": set(),
        "root_folders": set(),
        "file_patterns": set(),
        "root_files": set(),
        "root_file_patterns": set(),
    }
    for line in lines:
        if not line or line.startswith("#"):
            continue
        if line.startswith("/"):
            body = line[1:]
            if body.endswith("/"):
                groups["root_folders"].add(body[:-1])
            elif "*" in body:
                groups["root_file_patterns"].add(body)
            else:
                groups["root_files"].add(body)
        elif line.endswith("/"):
            body = line[:-1].removeprefix("**/")
            groups["folder_patterns" if "*" in body else "folders"].add(body)
        else:
            groups["file_patterns"].add(line)
    return groups


def _tools_in_the_manifest() -> dict[str, str]:
    """The tools that the generator puts into `__DOC__/_tools/`: the name of each and the kind of its template."""
    return {
        Path(entry["target"]).name: entry["kind"]
        for entry in load_manifest()["templates"]
        if entry["target"].startswith("__DOC__/_tools/")
    }


# ---------------------------------------------------------------- the archive and the check


@pytest.mark.parametrize(
    ("what", "archive", "check"),
    [
        pytest.param("folders", EXCLUDED_FOLDERS, IGNORED_FOLDERS, id="folders-of-any-depth"),
        pytest.param("root folders", EXCLUDED_ROOT_FOLDERS, IGNORED_ROOT_FOLDERS, id="folders-of-the-root"),
        pytest.param("root files", EXCLUDED_ROOT_FILES, WORKING_ROOT_FILES, id="files-of-the-root-by-name"),
        pytest.param("root file patterns", EXCLUDED_ROOT_FILE_PATTERNS, WORKING_ROOT_FILE_PATTERNS, id="files-of-the-root-by-mask"),
    ],
)
def test_the_archive_and_the_check_leave_out_the_same_things(what: str, archive: object, check: object) -> None:
    assert archive == check, f"the archive and the check disagree about the {what}"


# ---------------------------------------------------------------- the library and .gitignore


def test_every_line_of_gitignore_is_understood_by_the_test() -> None:
    lines = [line.strip() for line in GITIGNORE.read_text(encoding="utf-8").splitlines()]
    meaningful = [line for line in lines if line and not line.startswith("#")]

    assert sum(len(group) for group in _classify().values()) == len(meaningful)


def test_the_folders_of_any_depth_are_those_of_gitignore_and_the_intended_difference() -> None:
    assert EXCLUDED_FOLDERS == _classify()["folders"] | INTENDED_DIFFERENCES["folders"]


def test_the_only_folder_that_gitignore_does_not_name_is_the_one_of_git_itself() -> None:
    assert EXCLUDED_FOLDERS - _classify()["folders"] == {".git"}
    assert _classify()["folders"] - EXCLUDED_FOLDERS == set()


def test_the_folders_of_the_root_are_those_of_gitignore() -> None:
    assert EXCLUDED_ROOT_FOLDERS == _classify()["root_folders"]


def test_the_masks_of_the_folders_are_those_of_gitignore() -> None:
    assert set(EXCLUDED_FOLDER_PATTERNS) == _classify()["folder_patterns"]


def test_the_masks_of_the_files_are_those_of_gitignore() -> None:
    assert set(EXCLUDED_FILE_PATTERNS) == _classify()["file_patterns"]


def test_the_files_of_the_root_by_name_are_those_of_gitignore() -> None:
    assert EXCLUDED_ROOT_FILES == _classify()["root_files"]


def test_the_masks_of_the_files_of_the_root_are_those_of_gitignore() -> None:
    assert set(EXCLUDED_ROOT_FILE_PATTERNS) == _classify()["root_file_patterns"]


# ---------------------------------------------------------------- the manifest holds the guard


@pytest.mark.parametrize(
    ("whose", "names"),
    [
        pytest.param("the archive", lambda: EXCLUDED_ROOT_FILES, id="archive"),
        pytest.param("the check", lambda: WORKING_ROOT_FILES, id="check"),
        pytest.param("gitignore", lambda: _classify()["root_files"], id="gitignore"),
    ],
)
def test_the_names_of_the_tools_are_those_that_the_generator_puts_into_the_doc_folder(whose: str, names: object) -> None:
    tools = {name for name in _tools_in_the_manifest() if name.endswith(".py")}

    assert names() == tools | {TRIAL_FILE}, f"{whose} does not name the tools of the manifest"  # type: ignore[operator]


@pytest.mark.parametrize(
    "masks",
    [
        pytest.param(EXCLUDED_ROOT_FILE_PATTERNS, id="archive"),
        pytest.param(WORKING_ROOT_FILE_PATTERNS, id="check"),
        pytest.param(tuple(sorted(_classify()["root_file_patterns"])), id="gitignore"),
    ],
)
def test_every_batch_that_the_generator_puts_into_the_doc_folder_fits_the_mask(masks: tuple[str, ...]) -> None:
    batches = {name for name in _tools_in_the_manifest() if name.endswith(".txt")}

    assert batches == {"_create_files_batch.txt"}
    assert all(any(fnmatch.fnmatchcase(name, mask) for mask in masks) for name in batches)


def test_the_batches_that_the_commands_make_by_default_fit_the_mask() -> None:
    for name in ("mylib_batch.txt", "mylib_bare_batch.txt"):
        assert any(fnmatch.fnmatchcase(name, mask) for mask in EXCLUDED_ROOT_FILE_PATTERNS)


def test_the_trial_file_is_named_by_no_template_and_by_every_list() -> None:
    assert TRIAL_FILE not in _tools_in_the_manifest()
    assert TRIAL_FILE in EXCLUDED_ROOT_FILES
    assert TRIAL_FILE in WORKING_ROOT_FILES
    assert TRIAL_FILE in _classify()["root_files"]
