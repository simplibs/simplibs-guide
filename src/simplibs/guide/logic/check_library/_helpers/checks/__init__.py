from .check_files_exist import check_files_exist
from .check_files_match_template import check_files_match_template
from .check_license_year_agrees import check_license_year_agrees
from .check_links_resolve import check_links_resolve
from .check_namespace_has_no_init import check_namespace_has_no_init
from .check_no_comments_left import check_no_comments_left
from .check_no_placeholders_left import check_no_placeholders_left
from .check_no_todo_left import check_no_todo_left
from .check_no_tokens_left import check_no_tokens_left
from .check_python_agrees import check_python_agrees
from .check_version_agrees import check_version_agrees


_DESIGN_NOTES = """
# Checks Sub-Package

## Purpose
The checks of a library, one file each; `check_library` runs them. Nothing here leaves the library.

## Internal Components Registry

| Component                     | Type     | Description                                                                                   |
| :---------------------------- | :------- | :-------------------------------------------------------------------------------------------- |
| `check_files_exist`           | Function | Check that every file of the skeleton exists.                                                 |
| `check_files_match_template`  | Function | Check that the copies and the empty files are identical to their templates.                   |
| `check_license_year_agrees`   | Function | Check that the year of `LICENSE` is the year of the newest release of the CHANGELOG.          |
| `check_links_resolve`         | Function | Check that every link of a Markdown file points to a file, a folder or a heading that exists. |
| `check_namespace_has_no_init` | Function | Check that `src/simplibs/` has no `__init__.py`.                                              |
| `check_no_comments_left`      | Function | Check that no HTML comment(s) `<!--` is left in the README or the CHANGELOG.                  |
| `check_no_placeholders_left`  | Function | Check that no `<PLACEHOLDER>` is left in the README or the CHANGELOG.                         |
| `check_no_todo_left`          | Function | Check that no `TODO(simplibs)` is left in any text file.                                      |
| `check_no_tokens_left`        | Function | Check that no token `@@NAME@@` is left in any text file.                                      |
| `check_python_agrees`         | Function | Check that the Python versions agree in `pyproject.toml`, `tests.yml` and the README.         |
| `check_version_agrees`        | Function | Check that `version` in `pyproject.toml` is the newest release of the CHANGELOG.              |
| `_constants`                  | Folder   | The fixed values used here; not exported.                                                     |
| `_tools`                      | Folder   | The small steps used here; not exported.                                                      |
"""
