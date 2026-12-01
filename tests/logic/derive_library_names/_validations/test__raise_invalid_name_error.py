from collections.abc import Callable

import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.derive_library_names._validations._raise_invalid_name_error import _raise_invalid_name_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_invalid_name_error("Abc_d"),
        error_name="GUIDE_NAMES_INVALID_NAME_ERROR",
        what="The name of the library breaks the rules of the name.",
        value="Abc_d",
        expected="lowercase letters and digits, words joined by single hyphens, beginning with a letter (`extractor-html`)",
        how_to_fix=(
            "Write the name in lowercase and join the words with a hyphen, not with an underscore or a dot.",
            "Begin with a letter, and do not end with a hyphen.",
        ),
    )


@pytest.mark.parametrize("name", ["", "a-", "1a", "a--b"])
def test_the_name_that_was_given_is_the_value_of_the_error(name: str) -> None:
    with pytest.raises(GuideError) as caught:
        _raise_invalid_name_error(name)

    assert caught.value.value == name
