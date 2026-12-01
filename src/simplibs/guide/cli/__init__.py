# Inners
from .run_cli import run_cli


_DESIGN_NOTES = """
# Cli Sub-Package

## Purpose
The command line of the library: `simplibs-guide new`, `simplibs-guide check`, `simplibs-guide zip`, `simplibs-guide create-files`, `simplibs-guide create-batch` and `simplibs-guide create-bare-batch` (and `python -m simplibs.guide <command>`). The entry point of
`pyproject.toml` is `simplibs.guide.cli:run_cli`; it returns the exit code and the generated wrapper passes it on.

## Internal Components Registry

| Component | Type     | Description                                                                         |
| :-------- | :------- | :---------------------------------------------------------------------------------- |
| `run_cli` | Function | Parses the arguments, runs the command, prints a `GuideError` and returns the exit code. |
| `_helpers` | Folder  | The parser, the commands `new`, `check`, `zip`, `create-files`, `create-batch`, `create-bare-batch` and the printing; not exported.                       |

## Layering & Design
- The commands hold no logic of their own: they read the arguments, call `logic/` and print. What a library is made of is decided in `logic/scaffold_library`.
- The text of the commands is plain ASCII, so that it prints the same in every console, also on Windows.
"""
