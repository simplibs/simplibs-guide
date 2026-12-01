import re

import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import COMMENT_PATTERN


@pytest.mark.parametrize(
    ("text", "count"),
    [
        pytest.param("<!-- a comment -->", 1, id="a-comment"),
        pytest.param("text <!-- start of a comment that goes on\nand on -->", 1, id="the-start-of-a-long-comment"),
        pytest.param("<!--<!--", 2, id="two-starts"),
        pytest.param("a <!-- b --> c <!-- d -->", 2, id="two-comments"),
        pytest.param("<!---->", 1, id="an-empty-comment"),
    ],
)
def test_the_start_of_a_comment_is_found(text: str, count: int) -> None:
    assert len(COMMENT_PATTERN.findall(text)) == count


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("", id="empty"),
        pytest.param("<!- not a comment ->", id="one-hyphen"),
        pytest.param("<-- arrow -->", id="an-arrow"),
        pytest.param("end of a comment -->", id="only-the-end"),
        pytest.param("< !-- spaced", id="a-space-inside-the-start"),
        pytest.param("<!DOCTYPE html>", id="a-doctype"),
    ],
)
def test_what_only_looks_like_the_start_of_a_comment_is_not_found(text: str) -> None:
    assert COMMENT_PATTERN.findall(text) == []


def test_the_pattern_is_a_compiled_regular_expression() -> None:
    assert isinstance(COMMENT_PATTERN, re.Pattern)
