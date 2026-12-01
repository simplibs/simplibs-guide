import pytest

from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.load_manifest._validations._validate_relative_path import _validate_relative_path


ACCEPTED = [
    "a",
    "a/b",
    ".gitignore",
    ".github/workflows/tests.yml",
    "files/.gitignore.tmpl",
    "src/simplibs/@@IMPORT@@/__init__.py",
    "a b/c d",
    "a/b/",
    "a//b",
    "..a",
    "a..b",
    "a/..b/c",
]

# value -> a part of the sentence that says which rule it broke
REFUSED = [
    pytest.param(None, "is missing or is not a text", id="none"),
    pytest.param(5, "is missing or is not a text", id="int"),
    pytest.param(["a"], "is missing or is not a text", id="list"),
    pytest.param(b"a", "is missing or is not a text", id="bytes"),
    pytest.param("", "is missing or is not a text", id="empty"),
    pytest.param("/a", "is not a relative path", id="absolute"),
    pytest.param("/", "is not a relative path", id="root"),
    pytest.param("../a", "is not a relative path", id="up-at-the-start"),
    pytest.param("a/../b", "is not a relative path", id="up-in-the-middle"),
    pytest.param("a/..", "is not a relative path", id="up-at-the-end"),
    pytest.param("..", "is not a relative path", id="only-up"),
    pytest.param("a/b/../..", "is not a relative path", id="up-twice"),
    pytest.param("a\\b", "is not a relative path", id="backslash"),
    pytest.param("\\a", "is not a relative path", id="leading-backslash"),
    pytest.param("\\\\host\\share", "is not a relative path", id="network-share"),
    pytest.param("C:/x", "is not a relative path", id="drive-with-a-slash"),
    pytest.param("C:x", "is not a relative path", id="drive-without-a-slash"),
    pytest.param("c:", "is not a relative path", id="only-a-drive"),
    pytest.param("a:b", "is not a relative path", id="a-colon-after-one-letter-reads-as-a-drive"),
]


@pytest.mark.parametrize("value", ACCEPTED)
def test_a_relative_path_inside_the_folder_passes_and_nothing_is_returned(value: str) -> None:
    assert _validate_relative_path("label", "target", value) is None


@pytest.mark.parametrize(("value", "fragment"), REFUSED)
def test_a_value_that_is_not_such_a_path_is_refused(value: object, fragment: str) -> None:
    with pytest.raises(GuideError) as caught:
        _validate_relative_path("label", "target", value)

    assert caught.value.error_name == "GUIDE_MANIFEST_ENTRY_ERROR"
    assert fragment in caught.value.what


def test_the_error_names_the_entry_it_was_given() -> None:
    with pytest.raises(GuideError) as caught:
        _validate_relative_path("src/a.py", "target", "../a")

    assert caught.value.value == "src/a.py"


def test_the_error_names_the_key_that_was_checked() -> None:
    with pytest.raises(GuideError) as for_target:
        _validate_relative_path("label", "target", "/a")
    with pytest.raises(GuideError) as for_source:
        _validate_relative_path("label", "source", "/a")

    assert "`target` is not a relative path" in for_target.value.what
    assert "`source` is not a relative path" in for_source.value.what
    assert for_source.value.expected == "`source` is a relative path written with `/`, without `..` or a drive like `C:`"


def test_a_value_that_is_missing_says_what_the_key_should_be() -> None:
    with pytest.raises(GuideError) as caught:
        _validate_relative_path("label", "source", None)

    assert caught.value.what == "MANIFEST.toml breaks a rule: `source` is missing or is not a text."
    assert caught.value.expected == "`source` is a path written with `/`"
