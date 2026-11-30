import pytest

from simplibs.guide import GuideError
from simplibs.guide.logic.batch._validations import validate_batch_max_depth


@pytest.mark.parametrize("max_depth", [None, 0, 1, 25])
def test_no_limit_and_a_number_from_zero_up_are_accepted(max_depth: int | None) -> None:
    assert validate_batch_max_depth(max_depth) is None


@pytest.mark.parametrize("max_depth", [-1, -100])
def test_a_depth_below_zero_is_refused_and_named(max_depth: int) -> None:
    with pytest.raises(GuideError) as info:
        validate_batch_max_depth(max_depth)

    assert info.value.error_name == "GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR"
    assert info.value.value == str(max_depth)
