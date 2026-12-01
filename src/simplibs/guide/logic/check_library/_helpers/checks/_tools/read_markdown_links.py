import re
# Inners
from ._read_prose_lines import _read_prose_lines


def read_markdown_links(
    text: str,
) -> list[tuple[int, str]]:
    """Read the targets of the Markdown links of a text.

    Args:
        text: The text of a Markdown file.

    Returns:
        The line and the target of each link, in order: inline links `[text](target)`, images `![alt](target)` and definitions `[id]: target`; what stands in a fenced block or an inline code span is not a link.
    """

    links: list[tuple[int, str]] = []
    for number, line in _read_prose_lines(text):
        # 1. An inline code span shows a link, it is not one
        bare = re.sub(r"(?<!`)(`+)(?!`).+?(?<!`)\1(?!`)", "", line)

        # 2. A definition holds one target and nothing else; a footnote `[^1]:` is no link
        definition = re.match(r" {0,3}\[(?!\^)[^\]]+\]:[ \t]*(<[^>]*>|\S+)", bare)
        if definition:
            links.append((number, definition.group(1).strip("<>")))
            continue

        # 3. Inline links and images: the target ends at a space (the title) or at the closing bracket; one level of brackets inside it is allowed
        for found in re.finditer(r"\]\(\s*(<[^>]*>|(?:[^()\s]|\([^()\s]*\))*)", bare):
            links.append((number, found.group(1).strip("<>")))

    return links


_DESIGN_NOTES = """
# read_markdown_links — What a Page Points To

## Purpose
Finds the targets that the check of the links looks up. Only Markdown links are read; a link written as HTML (`<a href>`, `<img src>`) is not, because the guides and the READMEs of the
system write Markdown.

## Why `](` and Not the Whole Link
The text of a link may hold brackets, an image or a code span (`[![badge](a.svg)](b.md)`). Looking for `](` finds the target of each of them without parsing the text in front.
"""
