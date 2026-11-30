from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.check._validations import validate_library_folder_exists


def test_a_folder_that_exists_passes_and_nothing_is_returned(tmp_path: Path) -> None:
    assert validate_library_folder_exists(tmp_path) is None


def test_an_empty_folder_is_a_folder_like_any_other(tmp_path: Path) -> None:
    (tmp_path / "simplibs-demo").mkdir()

    assert validate_library_folder_exists(tmp_path / "simplibs-demo") is None


def test_the_current_folder_passes(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.chdir(tmp_path)

    assert validate_library_folder_exists(Path(".")) is None


def test_a_link_to_a_folder_passes(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    (tmp_path / "real").mkdir()
    symlink_or_skip(tmp_path / "link", tmp_path / "real", directory=True)

    assert validate_library_folder_exists(tmp_path / "link") is None


def test_a_path_that_does_not_exist_is_refused(tmp_path: Path) -> None:
    folder = tmp_path / "simplibs-demo"

    with pytest.raises(GuideError) as caught:
        validate_library_folder_exists(folder)

    assert caught.value.error_name == "GUIDE_CHECK_FOLDER_MISSING_ERROR"
    assert caught.value.value == str(folder)


def test_a_file_in_the_place_of_the_folder_is_refused_in_the_same_way(tmp_path: Path) -> None:
    path = tmp_path / "simplibs-demo"
    path.write_bytes(b"a file")

    with pytest.raises(GuideError) as caught:
        validate_library_folder_exists(path)

    assert caught.value.error_name == "GUIDE_CHECK_FOLDER_MISSING_ERROR"
    assert caught.value.value == str(path)


def test_a_link_to_nowhere_is_refused(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    symlink_or_skip(tmp_path / "link", tmp_path / "nowhere", directory=True)

    with pytest.raises(GuideError) as caught:
        validate_library_folder_exists(tmp_path / "link")

    assert caught.value.error_name == "GUIDE_CHECK_FOLDER_MISSING_ERROR"
