from .Finding import Finding
from .MANUAL_CHECKS import MANUAL_CHECKS
from .check_library import check_library


_DESIGN_NOTES = """
# Check Sub-Package

## Purpose
Looks at the folder of a library and lists what is not ready for the upload. It only reads and reports; it never changes a file.

## Internal Components Registry

| Component                       | Type     | Description                                                                   |
| :------------------------------ | :------- | :---------------------------------------------------------------------------- |
| `Finding`                       | Type     | One problem: a stable id, the check, the path and a sentence.                 |
| `MANUAL_CHECKS`                 | Constant | The points of the upload checklist that no tool can answer; the command prints them always. |
| `check_library`                 | Function | Runs every check on a folder and returns the findings.                        |
| `check_files_exist`             | Function | Every file of the skeleton is there.                                          |
| `check_files_match_template`    | Function | The copies and the empty files are identical to their templates.              |
| `check_no_tokens_left`          | Function | No `@@NAME@@` is left anywhere.                                               |
| `check_no_todo_left`            | Function | No `TODO(simplibs)` is left anywhere.                                         |
| `check_no_comments_left`        | Function | No `<!--` is left in the README or the CHANGELOG.                             |
| `check_no_placeholders_left`    | Function | No `<PLACEHOLDER>` is left in the README or the CHANGELOG.                    |
| `check_version_agrees`          | Function | `version` in `pyproject.toml` is the newest release of the CHANGELOG.         |
| `check_python_agrees`           | Function | The Python versions agree in `pyproject.toml`, `tests.yml` and the README.    |
| `check_license_year_agrees`     | Function | The year of `LICENSE` is the year of the newest release.                      |
| `check_namespace_has_no_init`   | Function | `src/simplibs/` has no `__init__.py`.                                         |
| `check_links_resolve`           | Function | Every Markdown link points to a file, a folder or a heading that exists.      |
| `_helpers`                      | Folder   | The reading of the folder and the patterns; not exported.                     |
| `_validations`                  | Folder   | The check of the folder and its error; not exported.                          |

## Layering & Design
- One check is one function that returns a list of findings; the id of a finding is the name of the check and the path, so the same problem has the same id in every run.
- A check has no exceptions of its own. The author may leave files out of the checks of a text (the four searches for something left, and the links) by a rule with a reason in `pyproject.toml`; a rule that matches no file is a finding.
"""
