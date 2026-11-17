import sys
from collections.abc import Sequence
# Outers
from ..errors import GuideError
# Inners
from ._helpers import build_parser


def run_cli(
    argv: Sequence[str] | None = None,
) -> int:
    """Run the command line of the library and return the exit code.

    Args:
        argv: The arguments after the name of the program; `None` for those of the command line.

    Returns:
        0 when the command did its work, 1 when it failed or was cancelled, 2 for a wrong usage, 130 after Ctrl+C.
    """

    # 1. The arguments; `--help` and a wrong usage end in SystemExit, which becomes the exit code here
    parser = build_parser()
    try:
        arguments = parser.parse_args(argv)
    except SystemExit as exit_signal:
        return exit_signal.code if isinstance(exit_signal.code, int) else 1

    # 2. The command; the one error of the library is printed as it is, with its advice
    try:
        return arguments.handler(arguments)
    except GuideError as error:
        print(error, file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("Cancelled.", file=sys.stderr)
        return 130


_DESIGN_NOTES = """
# run_cli — the Border of the Command Line

## Purpose
The only function that turns errors into exit codes, so that the commands can raise and return plainly and a test
can call a command without a process.

## Exit Codes
0 done, 1 an error of the library or a cancelled question, 2 a wrong usage (from `argparse`), 130 Ctrl+C.
"""
