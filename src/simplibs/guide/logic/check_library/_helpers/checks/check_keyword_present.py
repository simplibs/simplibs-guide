# Outers
from ...types import Finding
from .._commons import make_finding, read_pyproject
# Inners
from ._tools import get_project_table


def check_keyword_present(
    texts: dict[str, str],
    library_name: str,
) -> list[Finding]:
    """Check that the keywords of `pyproject.toml` hold the full name of the library.

    Args:
        texts: The path and the text of every text file of the folder.
        library_name: The name of the library with its prefix, such as `simplibs-text`.

    Returns:
        A finding `keyword-missing` if the keyword is not there; nothing if `pyproject.toml` is missing or unreadable.
    """

    # 1. Without a readable `pyproject.toml` there is nothing to compare
    data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
    if data is None:
        return []

    # 2. The keyword under which PyPI finds the library
    keywords = get_project_table(data).get("keywords", [])
    if isinstance(keywords, list) and library_name in keywords:
        return []

    return [make_finding("keyword-missing", "pyproject.toml", f"`keywords` lack {library_name!r}")]


_DESIGN_NOTES = """
# check_keyword_present — the Library Is Found by Its Name

## Purpose
The keyword `simplibs-<name>` is one of the fixed lines of the template and is easily lost in a hand-written list.
"""
