# Outers
from ...types import Finding
from .._commons import make_finding, read_pyproject
# Inners
from ._tools import get_project_table, get_table


def check_typing_agrees(
    texts: dict[str, str],
    import_name: str,
) -> list[Finding]:
    """Check that the three things that make a package typed come together: `py.typed`, `package-data` and the classifier.

    Args:
        texts: The path and the text of every text file of the folder.
        import_name: The import name of the library, the part after `simplibs.`.

    Returns:
        A finding `typing-differs` if some of the three are there and some are not; nothing if all or none are, or `pyproject.toml` is missing or unreadable.
    """

    # 1. Without a readable `pyproject.toml` there is nothing to compare
    data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
    if data is None:
        return []

    # 2. The three facts
    listed = get_table(data, "tool", "setuptools", "package-data").get(f"simplibs.{import_name}", [])
    classifiers = get_project_table(data).get("classifiers", [])
    facts = {
        f"the file src/simplibs/{import_name}/py.typed": f"src/simplibs/{import_name}/py.typed" in texts,
        f"`py.typed` in the package-data of `simplibs.{import_name}`": isinstance(listed, list) and "py.typed" in listed,
        "the classifier `Typing :: Typed`": isinstance(classifiers, list) and "Typing :: Typed" in classifiers,
    }

    # 3. All or nothing
    missing = [name for name, present in facts.items() if not present]
    if not missing or len(missing) == len(facts):
        return []

    return [make_finding("typing-differs", "pyproject.toml", f"the package is only half typed, missing: {', '.join(missing)}")]


_DESIGN_NOTES = """
# check_typing_agrees — Typed in Three Places or in None

## Purpose
`py.typed` reaches the wheel only when `package-data` names it, and the classifier tells the reader of PyPI. A library
that has only a part looks typed in the sources and is not for its users (4.8 of the structure guide).

## A Library That Is Not Typed
None of the three is a decision of the author, not a finding.
"""
