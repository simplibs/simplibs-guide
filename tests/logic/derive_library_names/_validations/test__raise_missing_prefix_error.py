from collections.abc import Callable

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.derive_library_names._validations._raise_missing_prefix_error import _raise_missing_prefix_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_missing_prefix_error("extractor"),
        error_name="GUIDE_NAMES_MISSING_PREFIX_ERROR",
        what="The name of the library folder does not start with `simplibs-`.",
        value="extractor",
        expected="`simplibs-<name>`, for example `simplibs-extractor-html`",
        how_to_fix=(
            "Rename the folder to `simplibs-<name>`.",
            "Run the command in that folder: the name of a library is always the name of its folder.",
        ),
    )


@pytest.mark.parametrize("folder", ["", "Simplibs-abc", " simplibs-abc", "my-folder"])
def test_the_folder_that_was_given_is_the_value_of_the_error(folder: str) -> None:
    with pytest.raises(GuideError) as caught:
        _raise_missing_prefix_error(folder)

    assert caught.value.value == folder
