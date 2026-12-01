import pytest

from simplibs.guide.logic.check_library._helpers._commons import read_pyproject


def test_valid_toml_is_returned_as_its_data() -> None:
    text = '[project]\nname = "simplibs-demo"\nversion = "0.1.0"\nclassifiers = ["a", "b"]\n\n[tool.pytest.ini_options]\ntestpaths = ["tests"]\n'

    assert read_pyproject(text) == {
        "project": {"name": "simplibs-demo", "version": "0.1.0", "classifiers": ["a", "b"]},
        "tool": {"pytest": {"ini_options": {"testpaths": ["tests"]}}},
    }


def test_an_empty_text_is_valid_toml_with_no_data() -> None:
    assert read_pyproject("") == {}


def test_a_text_with_comments_only_is_valid_toml_with_no_data() -> None:
    assert read_pyproject("# nothing but a comment\n") == {}


def test_the_content_is_not_judged_here() -> None:
    assert read_pyproject("anything = 1\n") == {"anything": 1}


@pytest.mark.parametrize(
    "text",
    [
        pytest.param("a = = 1", id="a-line-that-is-not-toml"),
        pytest.param("[project\nname = 'x'", id="an-unclosed-table"),
        pytest.param("a = 1\na = 2\n", id="a-key-twice"),
        pytest.param('a = "unclosed', id="an-unclosed-string"),
        pytest.param("\ufeff[project]\nname = 'x'\n", id="a-byte-order-mark-in-the-text"),
        pytest.param("just words", id="plain-words"),
    ],
)
def test_a_text_that_is_not_valid_toml_gives_none_and_no_error(text: str) -> None:
    assert read_pyproject(text) is None
