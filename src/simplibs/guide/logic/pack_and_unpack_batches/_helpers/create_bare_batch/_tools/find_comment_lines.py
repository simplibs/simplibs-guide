import io
import tokenize


def find_comment_lines(
    text: str,
) -> set[int]:
    """Find the lines that hold nothing but a comment.

    Args:
        text: The Python source, with LF as the line end.

    Returns:
        The numbers of the lines (from 1) whose first character after the indentation is `#`.

    Raises:
        tokenize.TokenError: If the text cannot be tokenized.
    """

    # 1. A comment is what the tokenizer says it is, so a `#` inside a string is never taken for one
    lines = text.split("\n")
    rows: set[int] = set()
    for token in tokenize.generate_tokens(io.StringIO(text).readline):
        if token.type == tokenize.COMMENT:
            row, column = token.start
            if not lines[row - 1][:column].strip():
                rows.add(row)

    return rows


_DESIGN_NOTES = """
# find_comment_lines - the Lines That Are Only a Comment

## Purpose
The comment lines of every indentation (also the shebang and `# type:` lines at the top) are what the bare code drops. A comment at the end of a line of code stays, because it belongs to
that line.
"""
