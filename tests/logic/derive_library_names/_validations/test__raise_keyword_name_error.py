from collections.abc import Callable

from simplibs.guide.logic.derive_library_names._validations._raise_keyword_name_error import _raise_keyword_name_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_keyword_name_error("async", "async"),
        error_name="GUIDE_NAMES_KEYWORD_NAME_ERROR",
        what="`simplibs.async` cannot be imported: `async` is a Python keyword.",
        value="async",
        expected="a name whose import name is not a Python keyword",
        how_to_fix=("Choose another name, or make it longer (`async` becomes `async-tools`).",),
    )


def test_the_sentence_names_the_import_name_and_the_value_is_the_name(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_keyword_name_error("x-y", "x_y"),
        error_name="GUIDE_NAMES_KEYWORD_NAME_ERROR",
        what="`simplibs.x_y` cannot be imported: `x_y` is a Python keyword.",
        value="x-y",
        expected="a name whose import name is not a Python keyword",
        how_to_fix=("Choose another name, or make it longer (`async` becomes `async-tools`).",),
    )
