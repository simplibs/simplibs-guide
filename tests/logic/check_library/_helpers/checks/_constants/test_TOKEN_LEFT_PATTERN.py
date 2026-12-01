import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import TOKEN_LEFT_PATTERN
from simplibs.guide.logic.scaffold_library._helpers._constants import TOKEN_PATTERN


SAMPLES = [
    "@@NAME@@",
    "a @@NAME@@ b",
    "@@NAME@@@@IMPORT@@",
    "@@NAME@@ and @@NAME@@",
    "@@@NAME@@@",
    "src/simplibs/@@IMPORT@@/__init__.py",
    "@@A@@",
    "",
    "@@",
    "@@@@",
    "@@name@@",
    "@@NAME2@@",
    "@@NA_ME@@",
    "@@ NAME@@",
    "@NAME@",
    "@@NAME@",
    "@@NA\nME@@",
    "@@ÉCOLE@@",
]


def test_the_whole_token_is_found() -> None:
    assert TOKEN_LEFT_PATTERN.findall("a @@NAME@@ b @@YEAR@@") == ["@@NAME@@", "@@YEAR@@"]


@pytest.mark.parametrize("text", SAMPLES)
def test_it_finds_the_tokens_that_the_generator_fills_in_and_nothing_else(text: str) -> None:
    assert TOKEN_LEFT_PATTERN.findall(text) == [match.group(0) for match in TOKEN_PATTERN.finditer(text)]
