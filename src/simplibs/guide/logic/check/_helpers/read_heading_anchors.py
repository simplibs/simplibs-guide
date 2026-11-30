import re
# Inners
from .read_prose_lines import read_prose_lines
from .slugify_heading import slugify_heading


def read_heading_anchors(
    text: str,
) -> set[str]:
    """Read the anchors that a Markdown page offers to a link.

    Args:
        text: The text of a Markdown file.

    Returns:
        The anchor of every heading outside a fenced block (a second heading with the same anchor gets `-1`, a third `-2`), and every `id="..."` and `name="..."` written in the page.
    """

    anchors: set[str] = set()
    counts: dict[str, int] = {}
    for _, line in read_prose_lines(text):

        # 1. A heading is up to three spaces, one to six `#`, a space and the text; closing `#` signs are not part of the text
        heading = re.match(r" {0,3}#{1,6}[ \t]+(.*?)[ \t]*$", line)
        if heading:
            slug = slugify_heading(re.sub(r"[ \t]+#+$", "", heading.group(1)))
            seen = counts.get(slug, 0)
            counts[slug] = seen + 1
            anchors.add(slug if seen == 0 else f"{slug}-{seen}")

        # 2. A place that the author named in HTML
        anchors.update(re.findall(r'\b(?:id|name)="([^"]+)"', line))

    return anchors


_DESIGN_NOTES = """
# read_heading_anchors — Where a Link May Land

## Purpose
The set of anchors of a page, so the check of the links can tell a link to a heading that exists from one to a heading that was renamed.

## What Is Not Read
Headings underlined with `===` or `---` (the guides use none) and the anchors of a line of code (`#L12`) are not read; a link to a file that is not Markdown is not checked for its anchor at all.
"""
