# Inners
from .cli import run_cli


_DESIGN_NOTES = """
# __main__ — `python -m simplibs.guide`

## Purpose
The same command as `simplibs-guide`, for an environment where the script folder is not on the path. It only passes
the exit code of `run_cli` on.

## The Guard
Importing the module must not start the command, so the call stands behind `if __name__ == "__main__"`. That is why
this file is the one whose notes do not stand last.
"""


if __name__ == "__main__":
    raise SystemExit(run_cli())
