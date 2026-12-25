from .CHECKED_DOCUMENTS import CHECKED_DOCUMENTS
from .COMMENT_PATTERN import COMMENT_PATTERN
from .DEPENDENCY_PATTERN import DEPENDENCY_PATTERN
from .INSTALLATION_PATTERN import INSTALLATION_PATTERN
from .LICENSE_YEAR_PATTERN import LICENSE_YEAR_PATTERN
from .PLACEHOLDER_PATTERN import PLACEHOLDER_PATTERN
from .PYTHON_PATTERNS import PYTHON_PATTERNS
from .RELEASE_HEADING_PATTERN import RELEASE_HEADING_PATTERN
from .TODO_PATTERN import TODO_PATTERN
from .TOKEN_LEFT_PATTERN import TOKEN_LEFT_PATTERN


_DESIGN_NOTES = """
# Constants Sub-Package

## Purpose
The fixed values that the code next to this folder uses. Nothing here leaves the library.

## Internal Components Registry

| Component                 | Type     | Description                                                                                                                                                                                                |
| :------------------------ | :------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `CHECKED_DOCUMENTS`       | Constant | The two documents that are searched for comments and placeholders: the ones a reader meets first.                                                                                                          |
| `COMMENT_PATTERN`         | Constant | The start of an HTML comment.                                                                                                                                                                              |
| `DEPENDENCY_PATTERN`      | Constant | A dependency of `pyproject.toml`: the name and the lower bound. |
| `INSTALLATION_PATTERN`    | Constant | The section *Installation* of a README. |
| `LICENSE_YEAR_PATTERN`    | Constant | The line of the licence with the year; the group is the year.                                                                                                                                              |
| `PLACEHOLDER_PATTERN`     | Constant | A `<PLACEHOLDER>`: a word or words in angle brackets, without a slash, an attribute or a known HTML tag. A link in angle brackets (`<https://…>`) has characters that this pattern does not allow.         |
| `PYTHON_PATTERNS`         | Constant | The places where a Python version is written: the lowest version of `requires-python`, the README badge, the sentence *Requires Python*, the matrix of `tests.yml`, a version inside it, and a classifier. |
| `RELEASE_HEADING_PATTERN` | Constant | The heading of a release, `## [0.1.0] - 2026-01-31`: the first group is the version, the second the year (`None` while the date is not written yet).                                                       |
| `TODO_PATTERN`            | Constant | A `TODO(simplibs)`: something the template left for the author.                                                                                                                                            |
| `TOKEN_LEFT_PATTERN`      | Constant | A token that the generator left or the author brought back: capital letters between two `@@`.                                                                                                              |
"""
