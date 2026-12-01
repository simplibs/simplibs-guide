from collections.abc import Callable
import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._validations import validate_batch_max_depth


@pytest.mark.parametrize("max_depth", [None, 0, 1, 25])
def test_no_limit_and_a_number_from_zero_up_are_accepted(max_depth: int | None) -> None:
    assert validate_batch_max_depth(max_depth) is None


@pytest.mark.parametrize("max_depth", [-1, -100])
def test_a_depth_below_zero_is_refused_and_named(max_depth: int) -> None:
    with pytest.raises(GuideError) as info:
        validate_batch_max_depth(max_depth)

    assert info.value.error_name == "GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR"
    assert info.value.value == str(max_depth)


@pytest.mark.parametrize("max_depth", [-1, -7])
def test_the_card_of_the_error_with_the_depth_as_the_value(assert_card: Callable[..., None], max_depth: int) -> None:
    assert_card(
        lambda: validate_batch_max_depth(max_depth),
        error_name="GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR",
        what="The depth cannot be below zero.",
        value=str(max_depth),
        expected="a whole number from 0 up, where 0 means the files of the folder itself",
        how_to_fix=(
            "Give `--max-depth 0` for the files of the folder itself, `1` for one level of folders below it, and so on.",
            "Or leave `--max-depth` out: the whole folder is packed.",
        ),
    )
