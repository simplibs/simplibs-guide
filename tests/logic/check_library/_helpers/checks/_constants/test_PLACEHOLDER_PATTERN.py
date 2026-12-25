import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import PLACEHOLDER_PATTERN


@pytest.mark.parametrize(
    ("text", "found"),
    [
        pytest.param("<name>", "<name>", id="a-word"),
        pytest.param("<library name>", "<library name>", id="two-words"),
        pytest.param("<short-description>", "<short-description>", id="a-hyphen"),
        pytest.param("<a_b.c>", "<a_b.c>", id="an-underscore-and-a-dot"),
        pytest.param("<Name>", "<Name>", id="a-capital"),
        pytest.param("<x1>", "<x1>", id="a-digit-after-a-letter"),
        pytest.param("# <title> of the project", "<title>", id="in-a-line"),
        pytest.param("<brand>", "<brand>", id="begins-like-a-tag-but-is-another-word"),
        pytest.param("<image name>", "<image name>", id="img-is-a-tag-image-is-not"),
        pytest.param("<paragraph>", "<paragraph>", id="p-is-a-tag-paragraph-is-not"),
    ],
)
def test_a_word_in_angle_brackets_is_a_placeholder(text: str, found: str) -> None:
    match = PLACEHOLDER_PATTERN.search(text)

    assert match is not None
    assert match.group(0) == found


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("", id="empty"),
        pytest.param("<br>", id="br"),
        pytest.param("<hr>", id="hr"),
        pytest.param("<p>", id="p"),
        pytest.param("<b>", id="b"),
        pytest.param("<i>", id="i"),
        pytest.param("<em>", id="em"),
        pytest.param("<code>", id="code"),
        pytest.param("<details>", id="details"),
        pytest.param("<summary>", id="summary"),
        pytest.param("<img>", id="img"),
        pytest.param("<table>", id="table"),
        pytest.param("</details>", id="a-closing-tag"),
        pytest.param("<br/>", id="a-self-closing-tag"),
        pytest.param("<name/>", id="a-slash-after-a-word"),
        pytest.param("<a/b>", id="a-slash-inside"),
        pytest.param('<a href="x">', id="an-attribute"),
        pytest.param("<https://example.com>", id="a-link-in-angle-brackets"),
        pytest.param("<>", id="empty-brackets"),
        pytest.param("<1>", id="begins-with-a-digit"),
        pytest.param("<!-- a comment -->", id="a-comment"),
        pytest.param("a < b > c", id="a-comparison"),
        pytest.param("<code example>", id="a-tag-with-something-after-it-reads-as-a-tag-with-an-attribute"),
        pytest.param("<summary text>", id="a-tag-and-a-space"),
        pytest.param("<název>", id="letters-outside-ascii"),
    ],
)
def test_an_html_tag_and_what_is_not_a_word_in_brackets_is_not_a_placeholder(text: str) -> None:
    assert PLACEHOLDER_PATTERN.search(text) is None


# Every tag that the pattern knows, written out by hand (the list of the pattern is not reused)
KNOWN_TAGS = [
    "br", "hr", "p", "b", "i", "u", "em", "strong", "code", "pre", "kbd", "sub", "sup",
    "details", "summary", "div", "span", "center", "img", "table", "tr", "td", "th",
    "thead", "tbody", "tfoot", "ul", "ol", "li", "dl", "dt", "dd", "h1", "h2", "h3", "h4", "h5", "h6",
    "small", "del", "ins", "blockquote",
]


@pytest.mark.parametrize("tag", KNOWN_TAGS)
def test_every_known_html_tag_is_left_alone_with_and_without_something_after_it(tag: str) -> None:
    assert PLACEHOLDER_PATTERN.search(f"<{tag}>") is None
    assert PLACEHOLDER_PATTERN.search(f"<{tag} text>") is None
    assert PLACEHOLDER_PATTERN.search(f"<{tag}-text>") is None


@pytest.mark.parametrize("tag", KNOWN_TAGS)
def test_a_word_that_only_begins_like_a_known_tag_is_a_placeholder(tag: str) -> None:
    assert PLACEHOLDER_PATTERN.search(f"<{tag}x>") is not None


@pytest.mark.parametrize("word", ["a", "s", "q", "source", "caption", "cite", "mark", "figure"])
def test_a_tag_that_is_also_a_word_for_a_placeholder_is_not_on_the_list(word: str) -> None:
    assert PLACEHOLDER_PATTERN.search(f"<{word}>") is not None


PYTHON_NAMES = ["string", "module", "lambda", "stdin", "frozen", "listcomp", "dictcomp", "setcomp", "genexpr"]


@pytest.mark.parametrize("name", PYTHON_NAMES)
def test_a_name_that_python_prints_in_angle_brackets_is_not_a_placeholder(name: str) -> None:
    assert PLACEHOLDER_PATTERN.search(f"<{name}>") is None


def test_a_traceback_line_with_a_frozen_module_is_not_a_placeholder() -> None:
    assert PLACEHOLDER_PATTERN.search("File <frozen runpy>, line 198, in _run_module_as_main") is None
    assert PLACEHOLDER_PATTERN.search('File "<string>", line 1, in <module>') is None


@pytest.mark.parametrize("name", PYTHON_NAMES)
def test_a_word_that_only_begins_like_a_python_name_is_a_placeholder(name: str) -> None:
    assert PLACEHOLDER_PATTERN.search(f"<{name}x>") is not None


@pytest.mark.parametrize("text", ["(?P<name>)", r"`(?P<year>\d{4})`", "a (?P<library name>)"])
def test_the_name_of_a_regex_group_is_not_a_placeholder(text: str) -> None:
    assert PLACEHOLDER_PATTERN.search(text) is None


@pytest.mark.parametrize("text", ["(<name>)", "?P<name>", "P<name>"])
def test_only_the_whole_opening_of_a_named_group_excuses_the_brackets(text: str) -> None:
    assert PLACEHOLDER_PATTERN.search(text) is not None
