import sys
from collections.abc import Sequence
# Outers
from ..exceptions import GuideError
# Inners
from ._helpers import build_parser, silence_closed_stdout


def run_cli(
    argv: Sequence[str] | None = None,
) -> int:
    """Run the command line of the library and return the exit code.

    Args:
        argv: The arguments after the name of the program; `None` for those of the command line.

    Returns:
        0 when the command did its work, 1 when it failed, was cancelled or found its output closed, 2 for a wrong usage, 130 after Ctrl+C.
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
    except BrokenPipeError:
        silence_closed_stdout()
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
0 done, 1 an error of the library, a cancelled question or a closed output, 2 a wrong usage (from `argparse`), 130 Ctrl+C.

## A Closed Pipe
A reader that stops reading (`simplibs-guide check | head`) closes the pipe, and the next `print` raises `BrokenPipeError`. It is no bug of the command, so it gets no traceback: the output is pointed at the null device, so that Python does not complain again when it flushes at exit, and the code is 1.
"""
