import re


def _read_prose_lines(
    text: str,
) -> list[tuple[int, str]]:
    """Cut the lines of a Markdown text that are not in a fenced code block.

    Args:
        text: The text of a Markdown file.

    Returns:
        The number (counted from 1, by the newline character) and the text of each line outside the fences, in order; the fence lines themselves are left out.
    """

    # 1. A fence opens with three or more backticks or tildes and closes with at least as many of the same one; an unclosed fence runs to the end
    lines: list[tuple[int, str]] = []
    fence: str | None = None
    for number, line in enumerate(text.split("\n"), start=1):
        stripped = line.strip()
        if fence is None:
            opening = re.match(r"(`{3,}|~{3,})(.*)$", stripped)
            if opening and not (opening.group(1)[0] == "`" and "`" in opening.group(2)):
                fence = opening.group(1)
                continue
            lines.append((number, line))
        elif re.fullmatch(re.escape(fence[0]) + "{" + str(len(fence)) + ",}", stripped):
            fence = None

    return lines


_DESIGN_NOTES = """
# _read_prose_lines — What Is Written for a Reader and Not Shown as Code

## Purpose
A guide shows links, headings and placeholders inside code blocks on purpose, to describe them. The check of the links and the reading of the headings
must not take them for real ones, so both start from the lines outside the fences.

## The Indentation
A fence may be indented (inside a list), so the line is stripped before it is looked at. A line such as ```` ```x``` ```` that holds backticks after the first three
is an inline code span and not a fence.
"""
