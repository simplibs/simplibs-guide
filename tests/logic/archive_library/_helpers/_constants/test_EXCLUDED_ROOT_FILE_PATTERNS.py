import fnmatch

import pytest

from simplibs.guide.logic.archive_library._helpers._constants import EXCLUDED_ROOT_FILE_PATTERNS


def test_the_files_that_are_left_out_only_in_the_root() -> None:
    assert EXCLUDED_ROOT_FILE_PATTERNS == ("*_batch.txt",)


@pytest.mark.parametrize("name", ["library_batch.txt", "library_bare_batch.txt", "_create_files_batch.txt"])
def test_the_batches_that_the_tools_make_fit_the_mask(name: str) -> None:
    assert any(fnmatch.fnmatchcase(name, pattern) for pattern in EXCLUDED_ROOT_FILE_PATTERNS)


@pytest.mark.parametrize("name", ["_create_files1.txt", "_create_files", "batch.txt", "library_batch.txt.bak", "library_batch.TXT"])
def test_the_old_mask_and_the_near_misses_do_not_fit(name: str) -> None:
    assert not any(fnmatch.fnmatchcase(name, pattern) for pattern in EXCLUDED_ROOT_FILE_PATTERNS)
