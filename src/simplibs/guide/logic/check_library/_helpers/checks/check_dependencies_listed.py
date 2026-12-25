import re
# Outers
from ...types import Finding
from .._commons import make_finding, read_pyproject
# Inners
from ._constants import DEPENDENCY_PATTERN, INSTALLATION_PATTERN
from ._tools import get_project_table


def check_dependencies_listed(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that *Installation* in the README names every runtime dependency of `pyproject.toml`.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `dependency-differs` for a dependency that the section does not name, or names with another lower bound; nothing if a file or the section is missing.
    """

    # 1. Both files and the section are needed
    data = read_pyproject(texts["pyproject.toml"]) if "pyproject.toml" in texts else None
    section = INSTALLATION_PATTERN.search(texts.get("README.md", ""))
    if data is None or section is None:
        return []

    # 2. Every dependency by its name; a bound only where the README writes one
    dependencies = get_project_table(data).get("dependencies", [])
    problems = []
    for entry in dependencies if isinstance(dependencies, list) else []:
        parsed = DEPENDENCY_PATTERN.match(str(entry))
        if parsed is None:
            continue
        name, bound = parsed.group(1), parsed.group(2)
        if not re.search(rf"(?<![\w-]){re.escape(name)}(?![\w-])", section.group(0)):
            problems.append(f"`{name}` is not named")
            continue
        written = re.findall(rf"(?<![\w-]){re.escape(name)}\s*>=\s*([\d.]*\d)", section.group(0))
        problems.extend(f"`{name}` says >={found}, `pyproject.toml` says >={bound}" for found in written if bound and found != bound)

    return [make_finding("dependency-differs", "README.md", "in *Installation*: " + "; ".join(problems))] if problems else []


_DESIGN_NOTES = """
# check_dependencies_listed — Installation Tells What Comes Along

## Purpose
The dependencies are decided in `pyproject.toml`; a reader meets them in *Installation* (chapter 7 of the structure
guide).

## What Is Not Compared
The CHANGELOG is history: a later release does not repeat the list. A name that the section mentions and that is not a
dependency is fine (\"you also need a validator\").
"""
