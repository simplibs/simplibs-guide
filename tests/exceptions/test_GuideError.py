import pytest

from simplibs.guide.exceptions import GuideError


def test_the_parts_stay_on_the_error_as_they_were_given() -> None:
    steps = ("Rename the folder.", "Run it again.")
    error = GuideError("GUIDE_SOME_ERROR", "Something broke.", value="abc", expected="something else", how_to_fix=steps)

    assert error.error_name == "GUIDE_SOME_ERROR"
    assert error.what == "Something broke."
    assert error.value == "abc"
    assert error.expected == "something else"
    assert error.how_to_fix == steps


def test_what_is_not_given_stays_empty() -> None:
    error = GuideError("GUIDE_SOME_ERROR", "Something broke.")

    assert error.value is None
    assert error.expected is None
    assert error.how_to_fix == ()


def test_the_name_and_the_sentence_can_be_given_as_keywords() -> None:
    error = GuideError(error_name="GUIDE_SOME_ERROR", what="Something broke.")

    assert (error.error_name, error.what) == ("GUIDE_SOME_ERROR", "Something broke.")


def test_everything_after_the_sentence_is_keyword_only() -> None:
    with pytest.raises(TypeError):
        GuideError("GUIDE_SOME_ERROR", "Something broke.", "abc")  # type: ignore[misc]


def test_the_name_and_the_sentence_are_required() -> None:
    with pytest.raises(TypeError):
        GuideError("GUIDE_SOME_ERROR")  # type: ignore[call-arg]
    with pytest.raises(TypeError):
        GuideError()  # type: ignore[call-arg]


def test_the_text_of_a_bare_error_is_one_line() -> None:
    assert str(GuideError("GUIDE_SOME_ERROR", "Something broke.")) == "GUIDE_SOME_ERROR: Something broke."


def test_the_text_of_a_full_error_is_the_card_the_commands_print() -> None:
    error = GuideError(
        "GUIDE_NAMES_INVALID_NAME_ERROR",
        "The name breaks the rules.",
        value="Abc",
        expected="lowercase letters",
        how_to_fix=("Write it in lowercase.", "Do not end with a hyphen."),
    )

    assert str(error) == (
        "GUIDE_NAMES_INVALID_NAME_ERROR: The name breaks the rules.\n"
        "  value:      'Abc'\n"
        "  expected:   lowercase letters\n"
        "  how to fix:\n"
        "    - Write it in lowercase.\n"
        "    - Do not end with a hyphen."
    )


def test_the_text_is_the_one_argument_of_the_exception() -> None:
    error = GuideError("GUIDE_SOME_ERROR", "Something broke.", value=1)

    assert error.args == ("GUIDE_SOME_ERROR: Something broke.\n  value:      1",)


def test_it_is_an_exception_that_is_raised_and_caught() -> None:
    with pytest.raises(GuideError) as caught:
        raise GuideError("GUIDE_SOME_ERROR", "Something broke.")

    assert isinstance(caught.value, Exception)
    assert caught.value.error_name == "GUIDE_SOME_ERROR"


def test_it_stands_on_its_own_and_is_not_a_subclass_of_a_builtin_error() -> None:
    assert GuideError.__mro__[1] is Exception
