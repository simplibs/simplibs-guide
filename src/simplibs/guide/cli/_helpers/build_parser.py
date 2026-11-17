import argparse
# Inners
from .run_check_command import run_check_command
from .run_new_command import run_new_command


def build_parser() -> argparse.ArgumentParser:
    """Build the parser of the arguments of `simplibs-guide`.

    Returns:
        The parser; every command sets `handler`, the function that runs it and returns the exit code.
    """

    # 1. The program and its commands; a command is required
    parser = argparse.ArgumentParser(
        prog="simplibs-guide",
        description="Tools for building a library of the simplibs system.",
    )
    commands = parser.add_subparsers(dest="command", required=True, metavar="command")

    # 2. `new`: the files of a new library, named by its folder
    new = commands.add_parser(
        "new",
        help="make the files of a new library in a folder",
        description=(
            "Make the files of a new library in a folder. The name of the library is the name of the folder "
            "(simplibs-<name>); existing files are skipped unless --force is given."
        ),
    )
    new.add_argument("folder", nargs="?", default=".", help="the folder of the library (default: the current folder)")
    new.add_argument("-y", "--yes", action="store_true", help="do not ask for confirmation")
    new.add_argument("--dry-run", action="store_true", help="only list what would be made; write nothing")
    new.add_argument("--force", action="store_true", help="overwrite the files that exist")
    new.set_defaults(handler=run_new_command)

    # 3. `check`: what is not ready for the upload; it changes nothing
    check = commands.add_parser(
        "check",
        help="list what is not ready for the upload in a library folder",
        description="Check a library folder against the templates and the facts of the checklist. Nothing is changed.",
    )
    check.add_argument("folder", nargs="?", default=".", help="the folder of the library (default: the current folder)")
    check.set_defaults(handler=run_check_command)

    return parser


_DESIGN_NOTES = """
# build_parser — One Place for the Look of the Command Line

## Purpose
The names of the commands and of their options are written once here, with their help. A new command adds one
`add_parser` block and one `handler`.

## `handler`
Each command sets `handler` with `set_defaults`, so that `run_cli` needs no list of commands: it calls what the
parser chose.
"""
