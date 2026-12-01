from typing import NoReturn
# Outers
from ....exceptions import GuideError


def _raise_missing_prefix_error(
    folder_name: str,
) -> NoReturn:
    """Raise the error for a folder name that does not start with `simplibs-`.

    Args:
        folder_name: The name that was given.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_NAMES_MISSING_PREFIX_ERROR",
        what="The name of the library folder does not start with `simplibs-`.",
        value=folder_name,
        expected="`simplibs-<name>`, for example `simplibs-extractor-html`",
        how_to_fix=(
            "Rename the folder to `simplibs-<name>`.",
            "Run the command in that folder: the name of a library is always the name of its folder.",
        ),
    )


_DESIGN_NOTES = """
# _raise_missing_prefix_error — the Folder Is Not Named After a Library

## Purpose
Every library of the system is `simplibs-<name>`, and the generator takes the name from the folder. A folder with
another name is most often a folder opened in the wrong place.
"""
