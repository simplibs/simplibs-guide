import re

import pytest

from simplibs.guide.logic.check_library._helpers.checks._constants import PYTHON_PATTERNS


def first_group(key: str, text: str) -> str | None:
    match = PYTHON_PATTERNS[key].search(text)
    return None if match is None else match.group(1)


def test_the_six_places_where_a_version_is_written() -> None:
    assert list(PYTHON_PATTERNS) == ["floor", "badge", "requires", "matrix", "version", "classifier"]
    assert all(isinstance(pattern, re.Pattern) for pattern in PYTHON_PATTERNS.values())


@pytest.mark.parametrize(
    ("text", "version"),
    [
        pytest.param(">=3.11", "3.11", id="plain"),
        pytest.param(">= 3.11", "3.11", id="a-space"),
        pytest.param(">=3.11,<4", "3.11", id="with-an-upper-bound"),
        pytest.param(">=3.11.2", "3.11", id="a-patch-number-is-cut"),
        pytest.param(">=  3.9", "3.9", id="a-version-with-one-digit"),
        pytest.param(">=3.14", "3.14", id="a-future-version"),
        pytest.param("==3.11", None, id="an-exact-version-is-no-floor"),
        pytest.param("<=3.11", None, id="an-upper-bound-is-no-floor"),
        pytest.param(">3.11", None, id="a-strict-lower-bound-is-no-floor"),
        pytest.param("", None, id="empty"),
    ],
)
def test_floor_is_the_lowest_version_of_requires_python(text: str, version: str | None) -> None:
    assert first_group("floor", text) == version


@pytest.mark.parametrize(
    ("text", "version"),
    [
        pytest.param("https://img.shields.io/badge/python-3.11%2B-blue", "3.11", id="the-badge"),
        pytest.param("![](https://img.shields.io/badge/python-3.9%2B-blue.svg)", "3.9", id="in-markdown"),
        pytest.param("badge/python-3.11+-blue", None, id="a-plus-that-is-not-encoded"),
        pytest.param("badge/python-3.11-blue", None, id="no-plus"),
        pytest.param("badge/python-3%2B-blue", None, id="no-minor-version"),
        pytest.param("", None, id="empty"),
    ],
)
def test_badge_is_the_version_of_the_python_badge(text: str, version: str | None) -> None:
    assert first_group("badge", text) == version


@pytest.mark.parametrize(
    ("text", "version"),
    [
        pytest.param("Requires Python 3.11+", "3.11", id="the-sentence"),
        pytest.param("**Requires Python 3.12+** and more", "3.12", id="in-bold"),
        pytest.param("requires python 3.11+", None, id="lowercase"),
        pytest.param("Requires Python 3.11", None, id="no-plus"),
        pytest.param("Requires Python 3+", None, id="no-minor-version"),
        pytest.param("", None, id="empty"),
    ],
)
def test_requires_is_the_version_of_the_sentence_in_the_readme(text: str, version: str | None) -> None:
    assert first_group("requires", text) == version


@pytest.mark.parametrize(
    ("text", "inside"),
    [
        pytest.param('python: ["3.11", "3.12"]', '"3.11", "3.12"', id="quoted-versions"),
        pytest.param("python: [3.11, 3.12]", "3.11, 3.12", id="plain-versions"),
        pytest.param('python:    [ "3.11" ]', ' "3.11" ', id="more-spaces"),
        pytest.param('python: [\n  "3.11",\n  "3.12",\n]', '\n  "3.11",\n  "3.12",\n', id="a-list-over-many-lines"),
        pytest.param('        python: ["3.11"]', '"3.11"', id="indented-in-yaml"),
        pytest.param("python: []", "", id="an-empty-list"),
        pytest.param('python: "3.11"', None, id="not-a-list"),
        pytest.param("", None, id="empty"),
    ],
)
def test_matrix_is_what_stands_in_the_list_of_python_versions(text: str, inside: str | None) -> None:
    assert first_group("matrix", text) == inside


def test_version_finds_every_version_inside_the_list_of_the_matrix() -> None:
    assert PYTHON_PATTERNS["version"].findall('"3.11", "3.12", "3.9", "3.14-dev"') == ["3.11", "3.12", "3.9", "3.14"]


@pytest.mark.parametrize(
    ("text", "version"),
    [
        pytest.param("Programming Language :: Python :: 3.11", "3.11", id="a-classifier"),
        pytest.param("Programming Language :: Python :: 3.9", "3.9", id="one-digit"),
        pytest.param("Programming Language :: Python :: 3", None, id="no-minor-version"),
        pytest.param("Programming Language :: Python :: 3.11 :: Only", None, id="something-after-it"),
        pytest.param("Programming Language :: Python :: 3.11 ", None, id="a-space-after-it"),
        pytest.param("Programming Language :: Python", None, id="the-language-only"),
        pytest.param("Programming Language :: Python :: Implementation :: CPython", None, id="another-classifier"),
    ],
)
def test_classifier_is_the_version_of_a_whole_classifier(text: str, version: str | None) -> None:
    assert first_group("classifier", text) == version
