# Outers
from ...types import Finding
# Inners
from ._constants import CHECKED_DOCUMENTS, PLACEHOLDER_PATTERN
from ._tools import scan_texts


def check_no_placeholders_left(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that no `<PLACEHOLDER>` is left in the README or the CHANGELOG.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `placeholder-left` for each of the two documents that holds one, with the count and the first line.
    """

    # 1. Only the two documents that a reader sees on the first page
    return scan_texts(texts, PLACEHOLDER_PATTERN, "placeholder-left", "`<PLACEHOLDER>`", paths=CHECKED_DOCUMENTS)


_DESIGN_NOTES = """
# check_no_placeholders_left — the Guidance of the Template Is Gone

## Purpose
The templates of the README and the CHANGELOG hold guidance in comments and in `<…>` placeholders. They belong to
the author's work, not to the released file.

## What Counts as a Placeholder
Angle brackets with a word or words inside, without a slash, an attribute or a known HTML tag (`<br>`, `<details>`, …).
A bare `<b>` is read as the HTML tag, not as a placeholder.
"""
