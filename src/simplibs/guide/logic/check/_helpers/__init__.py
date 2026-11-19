from .CHECKED_DOCUMENTS import CHECKED_DOCUMENTS
from .COMMENT_PATTERN import COMMENT_PATTERN
from .IGNORED_FOLDERS import IGNORED_FOLDERS
from .IGNORED_ROOT_FOLDERS import IGNORED_ROOT_FOLDERS
from .LICENSE_YEAR_PATTERN import LICENSE_YEAR_PATTERN
from .PLACEHOLDER_PATTERN import PLACEHOLDER_PATTERN
from .PYTHON_PATTERNS import PYTHON_PATTERNS
from .RELEASE_HEADING_PATTERN import RELEASE_HEADING_PATTERN
from .TODO_PATTERN import TODO_PATTERN
from .TOKEN_LEFT_PATTERN import TOKEN_LEFT_PATTERN
from .get_project_table import get_project_table
from .is_working_file import is_working_file
from .make_finding import make_finding
from .read_pyproject import read_pyproject
from .read_repository_texts import read_repository_texts
from .scan_texts import scan_texts


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The patterns the checks search with, and the reading of the folder. Nothing here leaves the library.

## Internal Components Registry

| Component                 | Type     | Description                                                              |
| :------------------------ | :------- | :----------------------------------------------------------------------- |
| `CHECKED_DOCUMENTS`       | Constant | The two documents searched for comments and placeholders.                |
| `IGNORED_FOLDERS`         | Constant | The folders that are not part of the repository, at any depth.           |
| `IGNORED_ROOT_FOLDERS`    | Constant | The folders that are not part of the repository, in the root only.       |
| `TOKEN_LEFT_PATTERN`      | Constant | A token `@@NAME@@` that stayed in a file.                                |
| `TODO_PATTERN`            | Constant | A `TODO(simplibs)`.                                                      |
| `COMMENT_PATTERN`         | Constant | An HTML comment `<!--`.                                                  |
| `PLACEHOLDER_PATTERN`     | Constant | A `<PLACEHOLDER>` that is not an HTML tag.                               |
| `RELEASE_HEADING_PATTERN` | Constant | The heading of a release of the CHANGELOG: its version and its year.     |
| `LICENSE_YEAR_PATTERN`    | Constant | The line `Copyright (c) <year>` of `LICENSE`.                            |
| `PYTHON_PATTERNS`         | Constant | The places where a Python version is written, one pattern for each.      |
| `get_project_table`       | Function | The table `[project]` of `pyproject.toml`, empty if it is damaged.       |
| `is_working_file`         | Function | Whether a path is a working file, which is not in the repository.        |
| `make_finding`            | Function | Builds a `Finding` with its id.                                          |
| `read_pyproject`          | Function | Reads `pyproject.toml` as TOML, or `None` when it cannot be read.        |
| `read_repository_texts`   | Function | The text files of the folder, without the folders that are not the repository. |
| `scan_texts`              | Function | Searches texts for a pattern and returns one finding per file.           |
"""
