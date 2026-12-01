from typing import NoReturn
# Outers
from ......exceptions import GuideError


def raise_batch_empty_error() -> NoReturn:
    """Raise the error for a text with no marker line.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing of the batch has been written yet
    raise GuideError(
        error_name="GUIDE_BATCH_EMPTY_ERROR",
        what="The batch has no marker line, so it holds no file.",
        expected="at least one line `# >>> relative/path`",
        how_to_fix=(
            "Start every file of the batch with a line `# >>> relative/path` and put its content under it.",
            "Check that the right file was given and that it is not empty.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_empty_error - a Text With No File

## Purpose
A batch without a marker would write nothing and look as if it worked, so it is an error.
"""
