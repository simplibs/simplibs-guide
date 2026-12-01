# Inners
from .GuideError import GuideError


_DESIGN_NOTES = """
# Errors Sub-Package

## Purpose
The error of the library: one class, `GuideError`, which every command catches, prints and turns into the exit code 1.

## Internal Components Registry

| Component    | Type   | Description                                                                  |
| :----------- | :----- | :--------------------------------------------------------------------------- |
| `GuideError` | Class  | The one error of the library: a plain message that says what to do next.     |
| `_helpers`   | Folder | Internal helpers of the error; not exported.                                 |

## Layering & Design
- `simplibs-guide` stands at level 00 and has no dependency, so it cannot raise through `simplibs-exception`. The error is its own and plain, and the style of the other libraries stays: the message says what happened and how to go on.
"""
