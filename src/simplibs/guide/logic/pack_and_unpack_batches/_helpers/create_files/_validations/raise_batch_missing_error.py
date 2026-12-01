from pathlib import Path
from typing import NoReturn
# Outers
from ......exceptions import GuideError


def raise_batch_missing_error(
    path: Path,
) -> NoReturn:
    """Raise the error for a batch file that does not exist.

    Args:
        path: Where the batch was looked for.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing of the batch has been written yet
    raise GuideError(
        error_name="GUIDE_BATCH_MISSING_ERROR",
        what="The batch file does not exist.",
        value=str(path),
        expected="a text file whose files start with lines `# >>> relative/path`",
        how_to_fix=(
            "Check the name of the batch and the folder you run the command from: a relative name is taken from there.",
            "Give the batch as the argument: `simplibs-guide create-files <batch>`.",
        ),
    )


_DESIGN_NOTES = """
# raise_batch_missing_error - the File Is Not There

## Purpose
The most common cause is a batch saved under another name or in another folder; the message shows the path that was looked in.
"""
