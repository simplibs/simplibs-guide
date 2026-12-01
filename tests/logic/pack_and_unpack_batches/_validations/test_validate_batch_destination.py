from collections.abc import Callable
from pathlib import Path

import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches._validations import validate_batch_destination


def test_a_file_in_folders_that_do_not_exist_yet_is_accepted(tmp_path: Path) -> None:
    assert validate_batch_destination(tmp_path.resolve(), "src/pkg/a.py") is None


def test_a_file_that_exists_is_accepted_because_it_is_written_again(tmp_path: Path) -> None:
    (tmp_path / "a.py").write_text("old", encoding="utf-8")

    assert validate_batch_destination(tmp_path.resolve(), "a.py") is None


def test_a_file_in_folders_that_exist_is_accepted(tmp_path: Path) -> None:
    (tmp_path / "src" / "pkg").mkdir(parents=True)

    assert validate_batch_destination(tmp_path.resolve(), "src/pkg/a.py") is None


@pytest.mark.parametrize(
    ("path", "file", "named"),
    [
        pytest.param("src/a.py", "src", "src", id="a-file-above-the-file"),
        pytest.param("src/pkg/a.py", "src", "src", id="a-file-high-above"),
        pytest.param("src/pkg/a.py", "src/pkg", "src/pkg", id="a-file-just-above"),
    ],
)
def test_a_file_where_a_folder_is_needed_is_refused_and_named(tmp_path: Path, path: str, file: str, named: str) -> None:
    target = tmp_path / file
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text("a file", encoding="utf-8")

    with pytest.raises(GuideError) as caught:
        validate_batch_destination(tmp_path.resolve(), path)

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert caught.value.value == path
    assert caught.value.what == f"A path of the batch cannot be used: `{named}` is a file, but a folder is needed."


def test_a_folder_where_a_file_is_needed_is_refused(tmp_path: Path) -> None:
    (tmp_path / "docs").mkdir()

    with pytest.raises(GuideError) as caught:
        validate_batch_destination(tmp_path.resolve(), "docs")

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"
    assert caught.value.what == "A path of the batch cannot be used: a folder of that name exists."


def test_a_link_that_leads_out_of_the_folder_is_refused(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    folder = tmp_path / "lib"
    folder.mkdir()
    (tmp_path / "outside").mkdir()
    symlink_or_skip(folder / "link", tmp_path / "outside", directory=True)

    with pytest.raises(GuideError) as caught:
        validate_batch_destination(folder.resolve(), "link/a.txt")

    assert caught.value.what == "A path of the batch cannot be used: it leads out of the folder through a link."


def test_a_link_to_a_file_outside_is_refused_too(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    folder = tmp_path / "lib"
    folder.mkdir()
    (tmp_path / "secret.txt").write_text("s", encoding="utf-8")
    symlink_or_skip(folder / "a.txt", tmp_path / "secret.txt")

    with pytest.raises(GuideError) as caught:
        validate_batch_destination(folder.resolve(), "a.txt")

    assert caught.value.error_name == "GUIDE_BATCH_PATH_INVALID_ERROR"


def test_a_link_that_stays_inside_the_folder_is_accepted(tmp_path: Path, symlink_or_skip: Callable[..., None]) -> None:
    folder = tmp_path / "lib"
    (folder / "real").mkdir(parents=True)
    symlink_or_skip(folder / "link", folder / "real", directory=True)

    assert validate_batch_destination(folder.resolve(), "link/a.txt") is None
