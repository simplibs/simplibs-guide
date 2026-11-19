import re
from collections.abc import Collection
# Outers
from ..Finding import Finding
# Inners
from .make_finding import make_finding


def scan_texts(
    texts: dict[str, str],
    pattern: re.Pattern[str],
    check: str,
    what: str,
    *,
    paths: Collection[str] | None = None,
) -> list[Finding]:
    """Search the texts for a pattern and make one finding for each file that holds it.

    Args:
        texts: The path and the text of every text file of the folder.
        pattern: What is searched for.
        check: The name of the check, for the id.
        what: What the pattern finds, in words, for the message.
        paths: Search only these files; `None` for all of them.

    Returns:
        A finding for each file that holds the pattern: how many times, and the line and text of the first one.
    """

    # 1. One finding per file keeps the list short
    findings = []
    for path, text in texts.items():
        if paths is not None and path not in paths:
            continue
        matches = list(pattern.finditer(text))
        if matches:
            line = text.count("\n", 0, matches[0].start()) + 1
            first = text.split("\n")[line - 1].strip()[:60]
            findings.append(make_finding(check, path, f"{len(matches)} x {what}, the first on line {line}: {first!r}"))

    return findings


_DESIGN_NOTES = """
# scan_texts — One Finding per File

## Purpose
The searches for a token, a TODO, a comment and a placeholder differ only in the pattern, so they share this loop.
One finding per file keeps the list short; it says how many matches there are and shows the first one.

## The Line
The line number is counted by the newline character, and the line that is shown is cut out by the same character.
`splitlines` is not used: it also breaks at a form feed or a lone carriage return, and it would show another line
than the one that was counted.
"""
