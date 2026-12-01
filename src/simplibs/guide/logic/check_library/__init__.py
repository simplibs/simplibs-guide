from .types import Finding
from .constants import MANUAL_CHECKS
from .check_library import check_library


_DESIGN_NOTES = """
# Check Sub-Package

## Purpose
Looks at the folder of a library and lists what is not ready for the upload. It only reads and reports; it never changes a file.

## Internal Components Registry

| Component       | Type     | Description                                                                                 |
| :-------------- | :------- | :------------------------------------------------------------------------------------------ |
| `Finding`       | Type     | One problem: a stable id, the check, the path and a sentence.                               |
| `MANUAL_CHECKS` | Constant | The points of the upload checklist that no tool can answer; the command prints them always. |
| `check_library` | Function | Runs every check on a folder and returns the findings.                                      |
| `_helpers`      | Folder   | What the files here use, sorted by who uses it; not exported.                               |
| `_validations`  | Folder   | The checks and the errors they raise; not exported.                                         |
| `constants`     | Folder   | The constants that leave the domain.                                                        |
| `types`         | Folder   | The types that leave the domain.                                                            |

## Layering & Design
- One check is one function that returns a list of findings; the id of a finding is the name of the check and the path, so the same problem has the same id in every run.
- A check has no exceptions of its own. The author may leave files out of the checks of a text (the four searches for something left, and the links) by a rule with a reason in `pyproject.toml`; a rule that matches no file is a finding.
"""
