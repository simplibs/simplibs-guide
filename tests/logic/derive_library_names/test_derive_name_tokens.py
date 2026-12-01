import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.derive_library_names import derive_name_tokens


# folder -> (NAME, IMPORT, UPPER)
DERIVED = [
    pytest.param("simplibs-anchor", ("anchor", "anchor", "ANCHOR"), id="one-word"),
    pytest.param("simplibs-guide", ("guide", "guide", "GUIDE"), id="the-library-itself"),
    pytest.param("simplibs-extractor-html", ("extractor-html", "extractor_html", "EXTRACTOR_HTML"), id="two-words"),
    pytest.param("simplibs-a-b-c", ("a-b-c", "a_b_c", "A_B_C"), id="three-words"),
    pytest.param("simplibs-a", ("a", "a", "A"), id="one-letter"),
    pytest.param("simplibs-x9", ("x9", "x9", "X9"), id="digit-in-a-word"),
    pytest.param("simplibs-a-1", ("a-1", "a_1", "A_1"), id="digit-as-a-word"),
    # not keywords: a soft keyword, a built-in and a constant written in lowercase can all be imported
    pytest.param("simplibs-match", ("match", "match", "MATCH"), id="soft-keyword-is-fine"),
    pytest.param("simplibs-print", ("print", "print", "PRINT"), id="builtin-is-fine"),
    pytest.param("simplibs-none", ("none", "none", "NONE"), id="lowercase-none-is-fine"),
    pytest.param("simplibs-async-tools", ("async-tools", "async_tools", "ASYNC_TOOLS"), id="keyword-as-a-longer-name"),
]

# folder -> error_name: the folder does not start with `simplibs-`, or is not even a text
MISSING_PREFIX = [
    pytest.param("extractor", id="no-prefix"),
    pytest.param("", id="empty"),
    pytest.param("simplibs", id="no-hyphen"),
    pytest.param("simplibs_abc", id="underscore-instead-of-hyphen"),
    pytest.param("Simplibs-abc", id="capital-s"),
    pytest.param("SIMPLIBS-ABC", id="all-capitals"),
    pytest.param(" simplibs-abc", id="space-before"),
    pytest.param("my-simplibs-abc", id="prefix-not-at-the-start"),
    pytest.param(None, id="None"),
    pytest.param(5, id="int"),
    pytest.param(b"simplibs-abc", id="bytes"),
    pytest.param(["simplibs-abc"], id="list"),
]

INVALID_NAME = [
    pytest.param("simplibs-", id="empty-name"),
    pytest.param("simplibs-Abc", id="capital"),
    pytest.param("simplibs-aBc", id="capital-inside"),
    pytest.param("simplibs-a_b", id="underscore"),
    pytest.param("simplibs-a.b", id="dot"),
    pytest.param("simplibs-a b", id="space"),
    pytest.param("simplibs-a--b", id="doubled-hyphen"),
    pytest.param("simplibs--a", id="begins-with-a-hyphen"),
    pytest.param("simplibs-a-", id="ends-with-a-hyphen"),
    pytest.param("simplibs-1a", id="begins-with-a-digit"),
    pytest.param("simplibs-abc\n", id="trailing-newline"),
    pytest.param("simplibs-é", id="accented-letter"),
    pytest.param("simplibs-a/b", id="slash"),
]

KEYWORD_NAME = [
    pytest.param("simplibs-class", id="class"),
    pytest.param("simplibs-async", id="async"),
    pytest.param("simplibs-await", id="await"),
    pytest.param("simplibs-import", id="import"),
    pytest.param("simplibs-lambda", id="lambda"),
    pytest.param("simplibs-pass", id="pass"),
    pytest.param("simplibs-for", id="for"),
]


@pytest.mark.parametrize(("folder", "tokens"), DERIVED)
def test_the_name_is_turned_into_its_three_shapes(folder: str, tokens: tuple[str, str, str]) -> None:
    assert derive_name_tokens(folder) == {"NAME": tokens[0], "IMPORT": tokens[1], "UPPER": tokens[2]}


def test_the_result_has_exactly_the_three_tokens() -> None:
    result = derive_name_tokens("simplibs-extractor-html")

    assert list(result) == ["NAME", "IMPORT", "UPPER"]
    assert all(type(value) is str for value in result.values())


def test_the_folder_can_be_given_as_a_keyword() -> None:
    assert derive_name_tokens(folder_name="simplibs-a") == {"NAME": "a", "IMPORT": "a", "UPPER": "A"}


def test_every_call_gives_a_new_dict_that_the_caller_may_change() -> None:
    first = derive_name_tokens("simplibs-a-b")
    first["NAME"] = "changed"

    assert derive_name_tokens("simplibs-a-b")["NAME"] == "a-b"


@pytest.mark.parametrize("folder", MISSING_PREFIX)
def test_a_folder_without_the_prefix_is_refused(folder: object) -> None:
    with pytest.raises(GuideError) as caught:
        derive_name_tokens(folder)  # type: ignore[arg-type]

    assert caught.value.error_name == "GUIDE_NAMES_MISSING_PREFIX_ERROR"


@pytest.mark.parametrize("folder", INVALID_NAME)
def test_a_name_that_breaks_the_rules_of_the_name_is_refused(folder: str) -> None:
    with pytest.raises(GuideError) as caught:
        derive_name_tokens(folder)

    assert caught.value.error_name == "GUIDE_NAMES_INVALID_NAME_ERROR"


@pytest.mark.parametrize("folder", KEYWORD_NAME)
def test_a_name_that_is_a_python_keyword_is_refused(folder: str) -> None:
    with pytest.raises(GuideError) as caught:
        derive_name_tokens(folder)

    assert caught.value.error_name == "GUIDE_NAMES_KEYWORD_NAME_ERROR"


def test_a_name_that_breaks_the_prefix_and_the_shape_is_reported_for_the_prefix() -> None:
    with pytest.raises(GuideError) as caught:
        derive_name_tokens("Simplibs-A_B")

    assert caught.value.error_name == "GUIDE_NAMES_MISSING_PREFIX_ERROR"
