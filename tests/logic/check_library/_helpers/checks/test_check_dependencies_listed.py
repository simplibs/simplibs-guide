import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_dependencies_listed import check_dependencies_listed


PROJECT = '''[project]
dependencies = ["simplibs-exception>=1.3.0", "other", "TODO(simplibs): a line"]
'''
README = "# x\n\n## 📦 Installation\n\n%s\n\n## Next\n\nsimplibs-exception other\n"


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({"pyproject.toml": PROJECT, "README.md": README % "[`simplibs-exception`](u) and other"}, id="named"),
        pytest.param({"pyproject.toml": PROJECT, "README.md": README % "simplibs-exception>=1.3.0, other."}, id="the-same-bound"),
        pytest.param({"pyproject.toml": PROJECT, "README.md": "# x\n"}, id="no-section"),
        pytest.param({"README.md": README % ""}, id="no-pyproject"),
        pytest.param({"pyproject.toml": "[[[", "README.md": README % ""}, id="unreadable"),
        pytest.param({"pyproject.toml": "[project]\ndependencies = 1\n", "README.md": README % ""}, id="not-a-list"),
    ],
)
def test_nothing_is_found(texts: dict[str, str]) -> None:
    assert check_dependencies_listed(texts) == []


@pytest.mark.parametrize(
    ("section", "message"),
    [
        pytest.param("other", "`simplibs-exception` is not named", id="missing"),
        pytest.param("simplibs-exception-extra other", "`simplibs-exception` is not named", id="a-longer-name"),
        pytest.param("simplibs-exception>=1.1.4 other", "`simplibs-exception` says >=1.1.4, `pyproject.toml` says >=1.3.0", id="an-old-bound"),
    ],
)
def test_a_difference_is_a_finding(section: str, message: str) -> None:
    (finding,) = check_dependencies_listed({"pyproject.toml": PROJECT, "README.md": README % section})

    assert finding["id"] == "dependency-differs:README.md"
    assert finding["message"] == f"in *Installation*: {message}"
