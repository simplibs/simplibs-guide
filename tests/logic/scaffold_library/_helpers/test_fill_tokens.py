import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.scaffold_library._helpers import fill_tokens


TOKENS = {"NAME": "demo-lib", "IMPORT": "demo_lib", "UPPER": "DEMO_LIB", "YEAR": "2026"}

# text -> the text with the tokens filled in
FILLED = [
    pytest.param("", "", id="empty"),
    pytest.param("no tokens here", "no tokens here", id="no-token"),
    pytest.param("@@NAME@@", "demo-lib", id="a-token-alone"),
    pytest.param("# @@NAME@@\n", "# demo-lib\n", id="in-a-line"),
    pytest.param("@@NAME@@ @@NAME@@", "demo-lib demo-lib", id="the-same-token-twice"),
    pytest.param("@@NAME@@/@@IMPORT@@/@@UPPER@@", "demo-lib/demo_lib/DEMO_LIB", id="three-tokens"),
    pytest.param("@@NAME@@@@IMPORT@@", "demo-libdemo_lib", id="side-by-side"),
    pytest.param("(c) @@YEAR@@", "(c) 2026", id="the-year"),
    pytest.param("src/simplibs/@@IMPORT@@/__init__.py", "src/simplibs/demo_lib/__init__.py", id="in-a-path"),
    pytest.param("a\r\n@@NAME@@\r\n", "a\r\ndemo-lib\r\n", id="the-line-ends-stay"),
    pytest.param("@@", "@@", id="bare-at-signs-stay"),
    pytest.param("@@name@@", "@@name@@", id="lowercase-is-not-a-token"),
    pytest.param("@@NAME2@@", "@@NAME2@@", id="a-digit-is-not-a-token"),
    pytest.param("@@@NAME@@@", "@demo-lib@", id="the-extra-at-signs-stay"),
    pytest.param("příliš @@NAME@@", "příliš demo-lib", id="letters-outside-ascii-stay"),
]


@pytest.mark.parametrize(("text", "result"), FILLED)
def test_every_token_is_replaced_by_its_value(text: str, result: str) -> None:
    assert fill_tokens(text, TOKENS, "the test") == result


def test_a_value_is_not_searched_for_tokens_again() -> None:
    tokens = {"NAME": "@@UPPER@@", "UPPER": "x"}

    assert fill_tokens("@@NAME@@ @@UPPER@@", tokens, "the test") == "@@UPPER@@ x"


def test_a_value_is_put_in_as_it_is_and_its_backslashes_and_groups_mean_nothing() -> None:
    tokens = {"NAME": "\\1 \\g<0> \\n C:\\x"}

    assert fill_tokens("[@@NAME@@]", tokens, "the test") == "[\\1 \\g<0> \\n C:\\x]"


def test_an_empty_value_removes_the_token() -> None:
    assert fill_tokens("a@@NAME@@b", {"NAME": ""}, "the test") == "ab"


def test_a_token_that_is_not_used_does_no_harm() -> None:
    assert fill_tokens("@@NAME@@", {"NAME": "x", "OTHER": "y"}, "the test") == "x"


def test_a_token_that_is_not_on_the_list_is_refused() -> None:
    with pytest.raises(GuideError) as caught:
        fill_tokens("a @@MISSING@@ b", TOKENS, "the template 'files/a.tmpl'")

    assert caught.value.error_name == "GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR"
    assert caught.value.value == "@@MISSING@@"


def test_the_error_names_what_was_being_filled_in_and_lists_the_known_tokens_alphabetically() -> None:
    with pytest.raises(GuideError) as caught:
        fill_tokens("@@MISSING@@", TOKENS, "the target 'x/@@MISSING@@'")

    assert caught.value.what == "A template uses a token that does not exist, in the target 'x/@@MISSING@@'."
    assert caught.value.expected == "one of @@IMPORT@@, @@NAME@@, @@UPPER@@, @@YEAR@@"


def test_the_first_unknown_token_is_the_one_reported() -> None:
    with pytest.raises(GuideError) as caught:
        fill_tokens("@@NAME@@ @@FIRST@@ @@SECOND@@", TOKENS, "the test")

    assert caught.value.value == "@@FIRST@@"


def test_with_no_tokens_at_all_every_token_of_the_text_is_unknown() -> None:
    with pytest.raises(GuideError) as caught:
        fill_tokens("@@NAME@@", {}, "the test")

    assert caught.value.value == "@@NAME@@"


def test_a_text_without_tokens_is_not_checked_against_the_list() -> None:
    assert fill_tokens("plain text", {}, "the test") == "plain text"


def test_the_tokens_are_not_changed() -> None:
    tokens = dict(TOKENS)

    fill_tokens("@@NAME@@ @@YEAR@@", tokens, "the test")

    assert tokens == TOKENS
