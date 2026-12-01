from .apply_ignore_rules import apply_ignore_rules
from .find_unused_ignore_rules import find_unused_ignore_rules
from .read_ignore_rules import read_ignore_rules


_DESIGN_NOTES = """
# Ignore Rules Sub-Package

## Purpose
Reads the ignore rules of `pyproject.toml`, checks them and applies them to the findings. Nothing here leaves the library.

## Internal Components Registry

| Component                  | Type     | Description                                                                     |
| :------------------------- | :------- | :------------------------------------------------------------------------------ |
| `apply_ignore_rules`       | Function | Take the files that the rules leave out of one check from the texts.            |
| `find_unused_ignore_rules` | Function | Report the rules that match no file.                                            |
| `read_ignore_rules`        | Function | Read the rules of `[[tool.simplibs-guide.check.ignore]]` from `pyproject.toml`. |
| `_constants`               | Folder   | The fixed values used here; not exported.                                       |
| `_tools`                   | Folder   | The small steps used here; not exported.                                        |
| `_types`                   | Folder   | The types used here; not exported.                                              |
| `_validations`             | Folder   | The checks and the errors they raise; not exported.                             |
"""
