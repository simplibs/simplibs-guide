from .CHECKED_DOCUMENTS import CHECKED_DOCUMENTS
from .COMMENT_PATTERN import COMMENT_PATTERN
from .DEFAULT_IGNORED_CHECKS import DEFAULT_IGNORED_CHECKS
from .IGNORABLE_CHECKS import IGNORABLE_CHECKS
from .IGNORED_FOLDERS import IGNORED_FOLDERS
from .IGNORED_ROOT_FOLDERS import IGNORED_ROOT_FOLDERS
from .IgnoreRule import IgnoreRule
from .LICENSE_YEAR_PATTERN import LICENSE_YEAR_PATTERN
from .PLACEHOLDER_PATTERN import PLACEHOLDER_PATTERN
from .PYTHON_PATTERNS import PYTHON_PATTERNS
from .RELEASE_HEADING_PATTERN import RELEASE_HEADING_PATTERN
from .TODO_PATTERN import TODO_PATTERN
from .TOKEN_LEFT_PATTERN import TOKEN_LEFT_PATTERN
from .WORKING_ROOT_FILE_PATTERNS import WORKING_ROOT_FILE_PATTERNS
from .WORKING_ROOT_FILES import WORKING_ROOT_FILES
from .apply_ignore_rules import apply_ignore_rules
from .find_unused_ignore_rules import find_unused_ignore_rules
from .get_project_table import get_project_table
from .is_working_file import is_working_file
from .iter_repository_files import iter_repository_files
from .make_finding import make_finding
from .matches_glob import matches_glob
from .read_heading_anchors import read_heading_anchors
from .read_ignore_rules import read_ignore_rules
from .read_markdown_links import read_markdown_links
from .read_prose_lines import read_prose_lines
from .read_pyproject import read_pyproject
from .read_repository_texts import read_repository_texts
from .resolve_link import resolve_link
from .scan_texts import scan_texts
from .slugify_heading import slugify_heading


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
The patterns the checks search with, the reading of the folder, and the reading of Markdown links and headings. Nothing here leaves the library.

## Internal Components Registry

| Component                 | Type     | Description                                                              |
| :------------------------ | :------- | :----------------------------------------------------------------------- |
| `CHECKED_DOCUMENTS`       | Constant | The two documents searched for comments and placeholders.                |
| `DEFAULT_IGNORED_CHECKS`  | Constant | The checks that a rule without `checks` leaves its files out of.         |
| `IGNORABLE_CHECKS`        | Constant | The checks whose files a rule may leave out; the names `checks` may hold. |
| `IGNORED_FOLDERS`         | Constant | The folders that are not part of the repository, at any depth.           |
| `IGNORED_ROOT_FOLDERS`    | Constant | The folders that are not part of the repository, in the root only.       |
| `WORKING_ROOT_FILE_PATTERNS` | Constant | The batches the tools make in the root of the library: working files, not in the repository. |
| `WORKING_ROOT_FILES`      | Constant | The tools copied into the root of the library: working files, not in the repository. |
| `IgnoreRule`              | Type     | A rule of the author: files left out of some checks, and why.            |
| `TOKEN_LEFT_PATTERN`      | Constant | A token `@@NAME@@` that stayed in a file.                                |
| `TODO_PATTERN`            | Constant | A `TODO(simplibs)`.                                                      |
| `COMMENT_PATTERN`         | Constant | An HTML comment `<!--`.                                                  |
| `PLACEHOLDER_PATTERN`     | Constant | A `<PLACEHOLDER>` that is not an HTML tag.                               |
| `RELEASE_HEADING_PATTERN` | Constant | The heading of a release of the CHANGELOG: its version and its year.     |
| `LICENSE_YEAR_PATTERN`    | Constant | The line `Copyright (c) <year>` of `LICENSE`.                            |
| `PYTHON_PATTERNS`         | Constant | The places where a Python version is written, one pattern for each.      |
| `apply_ignore_rules`      | Function | The texts without the files that the rules leave out of one check.       |
| `find_unused_ignore_rules`| Function | Reports a rule that matches no file.                                     |
| `get_project_table`       | Function | The table `[project]` of `pyproject.toml`, empty if it is damaged.       |
| `is_working_file`         | Function | Whether a path is a working file, which is not in the repository.        |
| `iter_repository_files`   | Function | Every file of the repository, whatever its kind; the one place that walks the folder. |
| `make_finding`            | Function | Builds a `Finding` with its id.                                          |
| `matches_glob`            | Function | Whether a path matches a pattern with `*`, `?` and `**`.                 |
| `read_heading_anchors`    | Function | The anchors that a Markdown page offers to a link.                       |
| `read_ignore_rules`       | Function | The rules of `[[tool.simplibs-guide.check.ignore]]` of `pyproject.toml`. |
| `read_markdown_links`     | Function | The line and the target of each Markdown link of a text.                 |
| `read_prose_lines`        | Function | The lines of a Markdown text that are not in a fenced code block.        |
| `read_pyproject`          | Function | Reads `pyproject.toml` as TOML, or `None` when it cannot be read.        |
| `read_repository_texts`   | Function | The text files of the folder, without the folders that are not the repository. |
| `resolve_link`            | Function | The place inside the library that the target of a link points to.        |
| `scan_texts`              | Function | Searches texts for a pattern and returns one finding per file.           |
| `slugify_heading`         | Function | The anchor that GitHub gives a heading.                                  |
"""
