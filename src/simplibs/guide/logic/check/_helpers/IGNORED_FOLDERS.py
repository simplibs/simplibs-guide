from typing import Final


IGNORED_FOLDERS: Final[frozenset[str]] = frozenset({".git", ".venv", "venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules"})
"""The folders that are not part of the repository, at any depth (a folder that ends with `.egg-info` is left out too)."""


_DESIGN_NOTES = """
# IGNORED_FOLDERS — Never Part of the Repository

## Purpose
The folders that git, the editor, the tests and the tools make by themselves. They are skipped wherever they are, because
no library keeps its own code in a folder of such a name.

## The Root Only
`dist`, `build` and `__DOC__` are in `IGNORED_ROOT_FOLDERS`: a library may have a package of that name
(`simplibs-build` has `src/simplibs/build/`).
"""
