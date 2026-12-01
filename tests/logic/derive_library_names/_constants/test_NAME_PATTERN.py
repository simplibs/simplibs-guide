import re

import pytest

from simplibs.guide.logic.derive_library_names._constants import NAME_PATTERN


# The shapes of a name that are accepted: words of lowercase letters and digits, joined by single hyphens, beginning with a letter
ACCEPTED = [
    "a",
    "abc",
    "a1",
    "x9",
    "a-b",
    "a-1",
    "a-12",
    "extractor-html",
    "extractor-python",
    "a1-2b-c3",
    "a-b-c-d-e",
]

# The shapes that are not: a begin that is not a letter, a hyphen where it does not belong, a case, a character outside the set, text around the name
REFUSED = [
    pytest.param("", id="empty"),
    pytest.param("A", id="one-capital"),
    pytest.param("Abc", id="begins-with-a-capital"),
    pytest.param("aBc", id="capital-inside"),
    pytest.param("1a", id="begins-with-a-digit"),
    pytest.param("1", id="only-a-digit"),
    pytest.param("-a", id="begins-with-a-hyphen"),
    pytest.param("a-", id="ends-with-a-hyphen"),
    pytest.param("-", id="only-a-hyphen"),
    pytest.param("a--b", id="doubled-hyphen"),
    pytest.param("a_b", id="underscore"),
    pytest.param("a.b", id="dot"),
    pytest.param("a b", id="space-inside"),
    pytest.param(" abc", id="space-before"),
    pytest.param("abc ", id="space-after"),
    pytest.param("abc\n", id="trailing-newline"),
    pytest.param("\nabc", id="leading-newline"),
    pytest.param("é", id="accented-letter"),
    pytest.param("ab-é", id="accented-letter-in-a-word"),
    pytest.param("a٣", id="arabic-indic-digit"),
    pytest.param("a１", id="fullwidth-digit"),
    pytest.param("a-b\n", id="word-then-newline"),
    pytest.param("simplibs/a", id="slash"),
]


@pytest.mark.parametrize("name", ACCEPTED)
def test_a_name_of_words_of_lowercase_letters_and_digits_is_accepted(name: str) -> None:
    assert NAME_PATTERN.fullmatch(name) is not None


@pytest.mark.parametrize("name", REFUSED)
def test_a_name_that_breaks_the_shape_is_refused(name: str) -> None:
    assert NAME_PATTERN.fullmatch(name) is None


def test_the_pattern_is_a_compiled_regular_expression() -> None:
    assert isinstance(NAME_PATTERN, re.Pattern)


def test_the_pattern_has_no_flags_so_the_case_matters() -> None:
    assert NAME_PATTERN.flags & re.IGNORECASE == 0
