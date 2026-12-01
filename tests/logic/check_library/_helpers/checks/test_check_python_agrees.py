import pytest

from simplibs.guide.logic.check_library._helpers.checks.check_python_agrees import check_python_agrees


PYPROJECT = """
[project]
name = "simplibs-demo"
version = "0.1.0"
requires-python = ">=3.11"
classifiers = [
    "Programming Language :: Python :: 3",
    "Programming Language :: Python :: 3.11",
    "Programming Language :: Python :: 3.12",
]
"""
README = "![python](https://img.shields.io/badge/python-3.11%2B-blue)\n\nRequires Python 3.11+\n"
WORKFLOW = 'jobs:\n  test:\n    strategy:\n      matrix:\n        python: ["3.11", "3.12"]\n'
WORKFLOW_PATH = ".github/workflows/tests.yml"


def agreeing() -> dict[str, str]:
    return {"pyproject.toml": PYPROJECT, "README.md": README, WORKFLOW_PATH: WORKFLOW}


def findings_of(texts: dict[str, str]) -> list[tuple[str, str]]:
    return [(finding["path"], finding["message"]) for finding in check_python_agrees(texts)]


def test_versions_that_agree_everywhere_give_nothing() -> None:
    assert check_python_agrees(agreeing()) == []


def test_a_finding_has_the_id_of_the_check_and_the_path() -> None:
    texts = agreeing() | {"README.md": README.replace("python-3.11", "python-3.9")}

    assert check_python_agrees(texts) == [
        {
            "id": "python-differs:README.md",
            "check": "python-differs",
            "path": "README.md",
            "message": "the Python badge says 3.9+, `requires-python` says 3.11",
        }
    ]


def test_the_sentence_of_the_readme_that_differs_is_a_finding() -> None:
    texts = agreeing() | {"README.md": README.replace("Requires Python 3.11+", "Requires Python 3.10+")}

    assert findings_of(texts) == [("README.md", "the sentence `Requires Python` says 3.10+, `requires-python` says 3.11")]


def test_the_problems_of_one_file_are_in_one_finding_in_the_order_badge_then_sentence() -> None:
    readme = "badge/python-3.9%2B-blue\n\nRequires Python 3.10+\n"

    assert findings_of(agreeing() | {"README.md": readme}) == [
        ("README.md", "the Python badge says 3.9+, `requires-python` says 3.11; the sentence `Requires Python` says 3.10+, `requires-python` says 3.11")
    ]


def test_every_badge_and_every_sentence_of_the_readme_is_compared() -> None:
    readme = "badge/python-3.11%2B-blue badge/python-3.8%2B-blue\nRequires Python 3.11+\n"

    assert findings_of(agreeing() | {"README.md": readme}) == [("README.md", "the Python badge says 3.8+, `requires-python` says 3.11")]


def test_the_lowest_python_of_the_matrix_must_be_the_floor() -> None:
    workflow = WORKFLOW.replace('["3.11", "3.12"]', '["3.10", "3.11", "3.12"]')

    assert findings_of(agreeing() | {WORKFLOW_PATH: workflow}) == [
        (WORKFLOW_PATH, "the lowest Python of the matrix is 3.10, `requires-python` says 3.11"),
        ("pyproject.toml", "the classifiers lack Python 3.10 of the matrix"),
    ]


def test_a_matrix_that_starts_higher_than_the_floor_is_a_finding_too() -> None:
    workflow = WORKFLOW.replace('["3.11", "3.12"]', '["3.12"]')

    assert findings_of(agreeing() | {WORKFLOW_PATH: workflow}) == [
        (WORKFLOW_PATH, "the lowest Python of the matrix is 3.12, `requires-python` says 3.11"),
    ]


def test_the_matrix_is_ordered_by_number_so_3_9_comes_before_3_10() -> None:
    pyproject = """
[project]
requires-python = ">=3.9"
classifiers = [
    "Programming Language :: Python :: 3.9",
    "Programming Language :: Python :: 3.10",
]
"""
    workflow = 'python: ["3.10", "3.9"]\n'

    assert check_python_agrees({"pyproject.toml": pyproject, WORKFLOW_PATH: workflow}) == []


def test_a_version_of_the_matrix_that_the_classifiers_do_not_list_is_a_finding() -> None:
    workflow = WORKFLOW.replace('["3.11", "3.12"]', '["3.11", "3.12", "3.13"]')

    assert findings_of(agreeing() | {WORKFLOW_PATH: workflow}) == [("pyproject.toml", "the classifiers lack Python 3.13 of the matrix")]


def test_every_missing_classifier_is_named_in_the_order_of_the_matrix() -> None:
    workflow = WORKFLOW.replace('["3.11", "3.12"]', '["3.14", "3.11", "3.13", "3.12"]')

    assert findings_of(agreeing() | {WORKFLOW_PATH: workflow}) == [
        ("pyproject.toml", "the classifiers lack Python 3.13 of the matrix; the classifiers lack Python 3.14 of the matrix")
    ]


def test_a_classifier_of_a_version_that_the_matrix_does_not_run_is_no_problem() -> None:
    workflow = WORKFLOW.replace('["3.11", "3.12"]', '["3.11"]')

    assert check_python_agrees(agreeing() | {WORKFLOW_PATH: workflow}) == []


def test_the_problems_of_the_files_are_sorted_by_path() -> None:
    pyproject = PYPROJECT.replace("    \"Programming Language :: Python :: 3.12\",\n", "")
    texts = {
        "pyproject.toml": pyproject,
        "README.md": "badge/python-3.9%2B-blue",
        WORKFLOW_PATH: WORKFLOW.replace('["3.11", "3.12"]', '["3.10", "3.11", "3.12"]'),
    }

    assert [path for path, _ in findings_of(texts)] == [WORKFLOW_PATH, "README.md", "pyproject.toml"]


def test_the_same_version_twice_in_the_matrix_counts_once() -> None:
    workflow = WORKFLOW.replace('["3.11", "3.12"]', '["3.11", "3.11", "3.12", "3.12"]')

    assert check_python_agrees(agreeing() | {WORKFLOW_PATH: workflow}) == []


def test_a_version_that_is_listed_twice_in_the_matrix_and_is_missing_in_the_classifiers_is_named_once() -> None:
    workflow = WORKFLOW.replace('["3.11", "3.12"]', '["3.11", "3.12", "3.13", "3.13"]')

    assert findings_of(agreeing() | {WORKFLOW_PATH: workflow}) == [("pyproject.toml", "the classifiers lack Python 3.13 of the matrix")]


def test_a_patch_number_in_requires_python_is_not_the_floor() -> None:
    texts = agreeing() | {"pyproject.toml": PYPROJECT.replace(">=3.11", ">=3.11.2")}

    assert check_python_agrees(texts) == []


def test_without_the_workflow_there_is_no_matrix_and_the_classifiers_are_not_compared() -> None:
    texts = {"pyproject.toml": PYPROJECT.replace("    \"Programming Language :: Python :: 3.12\",\n", ""), "README.md": README}

    assert check_python_agrees(texts) == []


def test_a_workflow_without_a_matrix_gives_nothing() -> None:
    assert check_python_agrees(agreeing() | {WORKFLOW_PATH: "jobs:\n  test:\n    runs-on: ubuntu-latest\n"}) == []


def test_an_empty_matrix_gives_nothing() -> None:
    assert check_python_agrees(agreeing() | {WORKFLOW_PATH: "python: []\n"}) == []


def test_without_the_readme_only_the_workflow_and_the_classifiers_are_compared() -> None:
    texts = {"pyproject.toml": PYPROJECT, WORKFLOW_PATH: WORKFLOW}

    assert check_python_agrees(texts) == []


@pytest.mark.parametrize(
    "texts",
    [
        pytest.param({}, id="no-files"),
        pytest.param({"README.md": README, WORKFLOW_PATH: WORKFLOW}, id="no-pyproject"),
        pytest.param({"pyproject.toml": "a = = 1", "README.md": "badge/python-3.9%2B-blue"}, id="a-pyproject-that-is-not-toml"),
    ],
)
def test_without_a_pyproject_that_can_be_read_there_is_nothing_to_compare(texts: dict[str, str]) -> None:
    assert check_python_agrees(texts) == []


@pytest.mark.parametrize(
    "pyproject",
    [
        pytest.param("", id="an-empty-file"),
        pytest.param("[project]\nname = 'x'\n", id="no-requires-python"),
        pytest.param('[project]\nrequires-python = ">3.11"\n', id="a-bound-that-is-no-floor"),
        pytest.param('[project]\nrequires-python = "==3.11"\n', id="an-exact-version"),
        pytest.param("[project]\nrequires-python = 5\n", id="a-number"),
        pytest.param('[project]\nrequires-python = ""\n', id="an-empty-text"),
        pytest.param('project = "x"\n', id="project-is-a-text"),
        pytest.param("project = 5\n", id="project-is-a-number"),
        pytest.param('project = ["a"]\n', id="project-is-a-list"),
    ],
)
def test_a_pyproject_without_a_lowest_version_is_one_finding_about_it(pyproject: str) -> None:
    assert findings_of({"pyproject.toml": pyproject}) == [("pyproject.toml", "`requires-python` has no lowest version like `>=3.11`")]


@pytest.mark.parametrize(
    "classifiers",
    [
        pytest.param("classifiers = 5\n", id="a-number"),
        pytest.param('classifiers = "Programming Language :: Python :: 3.11"\n', id="a-text"),
        pytest.param("classifiers = []\n", id="an-empty-list"),
        pytest.param("classifiers = [1, 2]\n", id="a-list-of-numbers"),
    ],
)
def test_classifiers_that_are_not_a_list_of_texts_list_no_version_and_do_not_crash(classifiers: str) -> None:
    pyproject = f'[project]\nrequires-python = ">=3.11"\n{classifiers}'

    assert findings_of({"pyproject.toml": pyproject, WORKFLOW_PATH: WORKFLOW}) == [
        ("pyproject.toml", "the classifiers lack Python 3.11 of the matrix; the classifiers lack Python 3.12 of the matrix")
    ]


def test_a_project_without_classifiers_lists_no_version() -> None:
    pyproject = '[project]\nrequires-python = ">=3.11"\n'

    assert [path for path, _ in findings_of({"pyproject.toml": pyproject, WORKFLOW_PATH: WORKFLOW})] == ["pyproject.toml"]


def test_the_texts_are_not_changed() -> None:
    texts = agreeing()

    check_python_agrees(texts)

    assert texts == agreeing()
