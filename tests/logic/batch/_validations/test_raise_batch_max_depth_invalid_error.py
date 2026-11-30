from typing import Callable

import pytest

from simplibs.guide.logic.batch._validations import raise_batch_max_depth_invalid_error


@pytest.mark.parametrize("max_depth", [-1, -7])
def test_the_card_of_the_error_with_the_depth_as_the_value(assert_card: Callable[..., None], max_depth: int) -> None:
    assert_card(
        lambda: raise_batch_max_depth_invalid_error(max_depth),
        error_name="GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR",
        what="The depth cannot be below zero.",
        value=str(max_depth),
        expected="a whole number from 0 up, where 0 means the files of the folder itself",
        how_to_fix=(
            "Give `--max-depth 0` for the files of the folder itself, `1` for one level of folders below it, and so on.",
            "Or leave `--max-depth` out: the whole folder is packed.",
        ),
    )
