# Outers
from ...types import Finding
from .._commons import make_finding, read_pyproject
# Inners
from ._tools import get_table


def check_coverage_agrees(
    texts: dict[str, str],
    import_name: str,
) -> list[Finding]:
    """Check that the coverage measures the package of this library and has the floor of 100 %.

    Args:
        texts: The path and the text of every text file of the folder.
        import_name: The import name of the library, the part after `simplibs.`.

    Returns:
        A finding `coverage-differs` if `source` does not name the package or `fail_under` is not 100; nothing if `pyproject.toml` is missing or unreadable.
    """

    # 1. Without a readable `pyproject.toml` there is nothing to compare
    data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
    if data is None:
        return []

    problems = []

    # 2. The measured package is this one; a copied file easily names another
    source = get_table(data, "tool", "coverage", "run").get("source")
    wanted = (f"simplibs.{import_name}", f"src/simplibs/{import_name}")
    if not isinstance(source, list) or not set(wanted) & set(map(str, source)):
        problems.append(f"`[tool.coverage.run] source` does not name `simplibs.{import_name}`")

    # 3. The floor
    if get_table(data, "tool", "coverage", "report").get("fail_under") != 100:
        problems.append("`[tool.coverage.report] fail_under` is not 100")

    return [make_finding("coverage-differs", "pyproject.toml", "; ".join(problems))] if problems else []


_DESIGN_NOTES = """
# check_coverage_agrees — the Coverage Measures This Library

## Purpose
A `pyproject.toml` copied from a sister library keeps her package in `source`. The coverage is then measured on
another package and a floor of 100 % proves nothing.
"""
