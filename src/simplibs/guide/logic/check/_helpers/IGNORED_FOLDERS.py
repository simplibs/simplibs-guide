from typing import Final


IGNORED_FOLDERS: Final[frozenset[str]] = frozenset({".git", ".venv", "venv", "__pycache__", "dist", "build", ".pytest_cache", ".mypy_cache", ".ruff_cache", "htmlcov", "node_modules", "__DOC__"})
"""The folders that are not part of the repository (a folder that ends with `.egg-info` is left out too)."""
