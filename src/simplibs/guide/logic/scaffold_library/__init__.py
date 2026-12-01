from .types import ScaffoldPlan, ScaffoldReport
from .plan_scaffold import plan_scaffold
from .scaffold_library import scaffold_library
from .write_scaffold import write_scaffold


_DESIGN_NOTES = """
# Scaffold Sub-Package

## Purpose
Makes the files of a new library from the templates: first a plan of everything that will be written, then the
writing. The commands call `scaffold_library`; the two steps are exported separately so that a command can show the
plan, or ask, between them.

## Internal Components Registry

| Component          | Type     | Description                                                                      |
| :----------------- | :------- | :------------------------------------------------------------------------------- |
| `ScaffoldPlan`     | Type     | The folders and the files (their whole content) that a library will get.         |
| `ScaffoldReport`   | Type     | What the writing did: made, overwritten, skipped.                                |
| `plan_scaffold`    | Function | Builds the plan from the manifest and the templates; writes nothing.             |
| `scaffold_library` | Function | The two steps in one call, for the folder of a library.                          |
| `write_scaffold`   | Function | Writes the plan into a folder (skips, overwrites or only reports, by the flags). |
| `_helpers`         | Folder   | What the files here use, sorted by who uses it; not exported.                    |
| `_validations`     | Folder   | The checks and the errors they raise; not exported.                              |
| `types`            | Folder   | The types that leave the domain.                                                 |

## Layering & Design
- Everything is built and checked in memory before the first file is written, so an error never leaves a half-made library.
- The name of the library is always the name of its folder (`derive_name_tokens`); this folder takes no other name.
"""
