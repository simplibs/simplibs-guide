import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_typing_agrees import check_typing_agrees


CLASSIFIER = '[project]\nclassifiers = ["Typing :: Typed"]\n'
DATA = '[tool.setuptools.package-data]\n"simplibs.demo" = ["py.typed"]\n'
MARKER = {"src/simplibs/demo/py.typed": ""}


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({"pyproject.toml": CLASSIFIER + DATA, **MARKER}, id="all-three"),
        pytest.param({"pyproject.toml": "[project]\n"}, id="none"),
        pytest.param({}, id="no-pyproject"),
        pytest.param({"pyproject.toml": "[[["}, id="unreadable"),
    ],
)
def test_all_or_none_gives_nothing(texts: dict[str, str]) -> None:
    assert check_typing_agrees(texts, "demo") == []


@pytest.mark.parametrize(
    ("texts", "missing"),
    [
        pytest.param({"pyproject.toml": CLASSIFIER + DATA}, "the file src/simplibs/demo/py.typed", id="no-marker"),
        pytest.param({"pyproject.toml": CLASSIFIER, **MARKER}, "`py.typed` in the package-data of `simplibs.demo`", id="no-package-data"),
        pytest.param({"pyproject.toml": DATA, **MARKER}, "the classifier `Typing :: Typed`", id="no-classifier"),
        pytest.param({"pyproject.toml": CLASSIFIER + DATA.replace("demo", "other"), **MARKER}, "`py.typed` in the package-data of `simplibs.demo`", id="another-package"),
    ],
)
def test_a_part_is_a_finding(texts: dict[str, str], missing: str) -> None:
    (finding,) = check_typing_agrees(texts, "demo")

    assert finding["id"] == "typing-differs:pyproject.toml"
    assert finding["message"] == f"the package is only half typed, missing: {missing}"
