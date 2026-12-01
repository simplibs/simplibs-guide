import fnmatch

import pytest

from simplibs.guide.logic.check_library._helpers._commons._constants import WORKING_ROOT_FILE_PATTERNS


def test_the_patterns_of_the_working_files_of_the_root() -> None:
    assert WORKING_ROOT_FILE_PATTERNS == ("*_batch.txt",)


def test_the_patterns_are_a_tuple() -> None:
    assert isinstance(WORKING_ROOT_FILE_PATTERNS, tuple)


@pytest.mark.parametrize("name", ["library_batch.txt", "library_bare_batch.txt", "_create_files_batch.txt"])
def test_the_batches_that_the_tools_make_fit_the_mask(name: str) -> None:
    assert any(fnmatch.fnmatchcase(name, pattern) for pattern in WORKING_ROOT_FILE_PATTERNS)


@pytest.mark.parametrize("name", ["_create_files1.txt", "_create_files", "_create_files_2.txt", "batch.txt", "library_batch.txt.bak", "library_batch.TXT"])
def test_the_old_mask_and_the_near_misses_do_not_fit(name: str) -> None:
    assert not any(fnmatch.fnmatchcase(name, pattern) for pattern in WORKING_ROOT_FILE_PATTERNS)
