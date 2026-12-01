# Outers
from ...types import Finding
from .._commons import make_finding, read_pyproject
# Inners
from ._constants import PYTHON_PATTERNS
from ._tools import get_project_table


def check_python_agrees(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that the Python versions agree in `pyproject.toml`, `tests.yml` and the README.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `python-differs` for each file that disagrees (the problems of one file are in one sentence); nothing if `pyproject.toml` is missing or unreadable.
    """

    # 1. The floor decides: `requires-python`
    data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
    if data is None:
        return []
    project = get_project_table(data)
    floor_match = PYTHON_PATTERNS["floor"].search(str(project.get("requires-python", "")))
    if floor_match is None:
        return [make_finding("python-differs", "pyproject.toml", "`requires-python` has no lowest version like `>=3.11`")]
    floor = floor_match.group(1)

    problems: dict[str, list[str]] = {}

    # 2. The badge and the sentence in the README say the same floor
    readme = texts.get("README.md", "")
    for key, what in (("badge", "the Python badge"), ("requires", "the sentence `Requires Python`")):
        for found in PYTHON_PATTERNS[key].findall(readme):
            if found != floor:
                problems.setdefault("README.md", []).append(f"{what} says {found}+, `requires-python` says {floor}")

    # 3. The matrix of the workflow starts at the floor, and the classifiers list every version of it
    matrix_match = PYTHON_PATTERNS["matrix"].search(texts.get(".github/workflows/tests.yml", ""))
    if matrix_match is not None:
        matrix = sorted(set(PYTHON_PATTERNS["version"].findall(matrix_match.group(1))), key=lambda text: tuple(map(int, text.split("."))))
        if matrix and matrix[0] != floor:
            problems.setdefault(".github/workflows/tests.yml", []).append(f"the lowest Python of the matrix is {matrix[0]}, `requires-python` says {floor}")
        classifiers = project.get("classifiers", [])
        listed = {found for entry in (classifiers if isinstance(classifiers, list) else []) for found in PYTHON_PATTERNS["classifier"].findall(str(entry))}
        for version in matrix:
            if version not in listed:
                problems.setdefault("pyproject.toml", []).append(f"the classifiers lack Python {version} of the matrix")

    return [make_finding("python-differs", path, "; ".join(messages)) for path, messages in sorted(problems.items())]


_DESIGN_NOTES = """
# check_python_agrees — One Floor, Everywhere

## Purpose
Row one of the table of facts (chapter 7 of the structure guide): the lowest version is the same in
`requires-python`, the badge and *Installation*; the classifiers list every version of the matrix.

## What Is Not Compared
A place that is absent is not a problem here (a missing README is found by `check_files_exist`). Only a place that
says a different number is.

## A Damaged File
A `[project]` that is not a table, or `classifiers` that are not a list, count as empty. The comparison then ends in a
finding about the missing lowest version, never in a crash.
"""
