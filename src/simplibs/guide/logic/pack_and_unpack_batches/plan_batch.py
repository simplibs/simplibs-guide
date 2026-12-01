from collections.abc import Collection
# Inners
from ._helpers.plan_batch import parse_batch_path, split_batch
from ._validations import raise_batch_duplicate_path_error


def plan_batch(
    text: str,
    *,
    allowed_roots: Collection[str] = (),
) -> dict[str, str]:
    """Cut a batch into the files it holds; any wrong path stops everything before a file is written.

    Args:
        text: The text of the batch: files split by lines `# >>> relative/path`.
        allowed_roots: The first folders a path may start with, for example `("src", "tests")`; empty means any.

    Returns:
        The content of every file by its path, relative to the folder and written with `/`, in the order of the batch.

    Raises:
        GuideError: If the text has no marker line, a path leaves the folder, names no file, starts outside the allowed folders, or is listed twice.
    """

    # 1. Every block of the text, its path cleaned and checked; a path listed twice would have the later block overwrite the earlier one
    plan: dict[str, str] = {}
    for path_text, content in split_batch(text):
        path = parse_batch_path(path_text, allowed_roots)
        if path in plan:
            raise_batch_duplicate_path_error(path)
        plan[path] = content

    return plan


_DESIGN_NOTES = """
# plan_batch - the Whole Batch Checked in Memory

## Purpose
The text is cut and every path is checked here, before anything touches the disk. A dictionary keeps the order in
which the files were written in the batch.

## The Content Is Not Encoded Yet
The plan holds the text of each file as it was cut out, without the empty lines around it. How it becomes bytes (an
empty file, or one newline at the end) is decided by `write_batch`, so a plan can be read and compared as plain text.
"""
