# Outers
from ...types import Finding
# Inners
from ._constants import CHECKED_DOCUMENTS, COMMENT_PATTERN
from ._tools import scan_texts


def check_no_comments_left(
    texts: dict[str, str],
) -> list[Finding]:
    """Check that no HTML comment(s) `<!--` is left in the README or the CHANGELOG.

    Args:
        texts: The path and the text of every text file of the folder.

    Returns:
        A finding `comment-left` for each of the two documents that holds one, with the count and the first line.
    """

    # 1. Only the two documents that a reader sees on the first page
    return scan_texts(texts, COMMENT_PATTERN, "comment-left", "HTML comment(s) `<!--`", paths=CHECKED_DOCUMENTS)


_DESIGN_NOTES = """
# check_no_comments_left — the Guidance of the Template Is Gone

## Purpose
The templates of the README and the CHANGELOG hold guidance in comments and in `<…>` placeholders. They belong to
the author's work, not to the released file.

## What Counts as a Comment
The start `<!--` of an HTML comment, wherever it stands in the two documents. The `<…>` placeholders are the business
of `check_no_placeholders_left`.
"""
