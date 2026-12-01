from pathlib import Path

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._tools import is_within_depth


@pytest.mark.parametrize(
    ("path", "max_depth", "expected"),
    [
        pytest.param("a.py", 0, True, id="a-file-of-the-folder-itself-at-depth-0"),
        pytest.param("sub/a.py", 0, False, id="one-folder-down-is-too-deep-for-0"),
        pytest.param("sub/a.py", 1, True, id="one-folder-down-at-depth-1"),
        pytest.param("sub/deeper/a.py", 1, False, id="two-folders-down-is-too-deep-for-1"),
        pytest.param("sub/deeper/a.py", 2, True, id="two-folders-down-at-depth-2"),
        pytest.param("sub/a.py", 5, True, id="a-limit-far-above-the-file"),
        pytest.param("a.py", 5, True, id="a-file-of-the-folder-itself-at-depth-5"),
    ],
)
def test_a_file_is_within_the_depth_when_the_folders_above_it_are_not_more(path: str, max_depth: int, expected: bool) -> None:
    assert is_within_depth(Path(path), max_depth) is expected


@pytest.mark.parametrize("path", ["a.py", "sub/a.py", "a/b/c/d/e/f/g/h.py"])
def test_without_a_limit_every_depth_is_fine(path: str) -> None:
    assert is_within_depth(Path(path), None) is True


def test_the_dots_in_a_name_are_not_folders() -> None:
    assert is_within_depth(Path("a.b.c.txt"), 0) is True
