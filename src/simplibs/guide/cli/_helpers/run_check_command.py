import argparse
from pathlib import Path
# Outers
from ...logic.check import MANUAL_CHECKS, check_library
# Inners
from .format_findings import format_findings


def run_check_command(
    arguments: argparse.Namespace,
) -> int:
    """Run the command `check`: check a library folder and print what is not ready, then what only a person can answer.

    Args:
        arguments: The parsed arguments: `folder`.

    Returns:
        0 when nothing was found, 1 when there are findings.

    Raises:
        GuideError: If the folder does not exist, its name is not valid, or the templates are broken.
    """

    # 1. Check the folder; nothing is changed on the disk
    root = Path(arguments.folder).resolve()
    print(f"Checking: {root}")
    findings = check_library(root)

    # 2. The findings, then the points that no tool can answer; they are printed even when nothing was found
    print(*format_findings(findings), sep="\n")
    print("\nTo check by hand:")
    print(*(f"  [ ] {point}" for point in MANUAL_CHECKS), sep="\n")

    return 1 if findings else 0


_DESIGN_NOTES = """
# run_check_command — Findings First, Then the Hand Work

## Purpose
Everything the user sees of `check`. The exit code follows the findings, so that a script can stop on them; the
list to check by hand is printed every time, because a clean result of the tool is not the whole checklist.

## No Logic of Its Own
`check_library` decides what is wrong. This function only prints it.
"""
