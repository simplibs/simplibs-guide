import contextlib
import os
import sys


def silence_closed_stdout() -> None:
    """Point the standard output at the null device, after the reader of the pipe it was writing to has closed it.

    Returns:
        Nothing. A standard output that has no file number (a test, a replaced stream) or cannot be redirected is left as it is.
    """

    # 1. Without this Python writes `Exception ignored ... BrokenPipeError` once more, when it flushes the closed pipe at exit
    with contextlib.suppress(OSError, ValueError):
        null = os.open(os.devnull, os.O_WRONLY)
        try:
            os.dup2(null, sys.stdout.fileno())
        finally:
            os.close(null)


_DESIGN_NOTES = """
# silence_closed_stdout — a Reader That Stopped Reading

## Purpose
`simplibs-guide check | head` ends when `head` has its lines: it closes the pipe, and the next write raises `BrokenPipeError`. The command has done
nothing wrong, and a traceback would be noise. The output is pointed at the null device so that the flush at exit has nothing to fail on.

## Why Suppress
A stream that has no file number (the capture of a test, a replaced `sys.stdout`) has nothing to redirect, and a number that cannot be used is
not worth a second error on top of the first one. In both cases the output stays as it was.
"""
