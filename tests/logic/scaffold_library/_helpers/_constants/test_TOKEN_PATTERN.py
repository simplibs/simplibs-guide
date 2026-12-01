import re

import pytest

from simplibs.guide.logic.scaffold_library._helpers._constants import TOKEN_PATTERN


# text -> the names of the tokens that are found in it, in the order they stand
FOUND = [
    pytest.param("@@NAME@@", ["NAME"], id="a-token-alone"),
    pytest.param("a @@NAME@@ b", ["NAME"], id="a-token-in-a-text"),
    pytest.param("@@NAME@@@@IMPORT@@", ["NAME", "IMPORT"], id="two-tokens-side-by-side"),
    pytest.param("@@NAME@@ and @@NAME@@", ["NAME", "NAME"], id="the-same-token-twice"),
    pytest.param("@@UPPER@@\n@@YEAR@@", ["UPPER", "YEAR"], id="tokens-on-two-lines"),
    pytest.param("@@@NAME@@@", ["NAME"], id="an-extra-at-sign-on-each-side"),
    pytest.param("src/simplibs/@@IMPORT@@/__init__.py", ["IMPORT"], id="a-token-in-a-path"),
    pytest.param("@@A@@", ["A"], id="one-letter"),
]

# text with no token in it: the shapes that only look like one
NOT_FOUND = [
    pytest.param("", id="empty"),
    pytest.param("@@", id="bare-at-signs"),
    pytest.param("@@@@", id="four-at-signs"),
    pytest.param("@@name@@", id="lowercase"),
    pytest.param("@@Name@@", id="a-capital-and-lowercase"),
    pytest.param("@@NAME2@@", id="a-digit"),
    pytest.param("@@NA_ME@@", id="an-underscore"),
    pytest.param("@@NA ME@@", id="a-space"),
    pytest.param("@@ NAME@@", id="a-space-before"),
    pytest.param("@@NAME @@", id="a-space-after"),
    pytest.param("@NAME@", id="one-at-sign"),
    pytest.param("@@NAME@", id="closed-by-one-at-sign"),
    pytest.param("@NAME@@", id="opened-by-one-at-sign"),
    pytest.param("@@NA\nME@@", id="a-line-break-inside"),
    pytest.param("@@ÉCOLE@@", id="an-accented-capital"),
    pytest.param("@@@@NAME", id="not-closed"),
    pytest.param("{NAME}", id="braces"),
    pytest.param("<NAME>", id="angle-brackets"),
]


@pytest.mark.parametrize(("text", "names"), FOUND)
def test_a_token_is_found_by_its_name(text: str, names: list[str]) -> None:
    assert TOKEN_PATTERN.findall(text) == names


@pytest.mark.parametrize("text", NOT_FOUND)
def test_a_text_that_only_looks_like_a_token_has_none(text: str) -> None:
    assert TOKEN_PATTERN.findall(text) == []


def test_the_group_is_the_name_without_the_at_signs() -> None:
    match = TOKEN_PATTERN.search("x @@IMPORT@@ y")

    assert match is not None
    assert match.group(0) == "@@IMPORT@@"
    assert match.group(1) == "IMPORT"


def test_the_pattern_is_a_compiled_regular_expression_without_flags_so_the_case_matters() -> None:
    assert isinstance(TOKEN_PATTERN, re.Pattern)
    assert TOKEN_PATTERN.flags & re.IGNORECASE == 0
