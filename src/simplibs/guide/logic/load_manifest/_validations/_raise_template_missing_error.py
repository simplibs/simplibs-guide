from typing import NoReturn
# Outers
from ....exceptions import GuideError


def _raise_template_missing_error(
    source: str,
) -> NoReturn:
    """Raise the error for a source of an active entry that does not exist.

    Args:
        source: The `source` of the entry, relative to the folder `templates/`.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR",
        what="A template that MANIFEST.toml lists is not in the package.",
        value=source,
        expected="a file under the folder `templates/` of the package",
        how_to_fix=(
            "Write the template, or mark the entry with `status = \"pending\"` until it exists.",
            "Reinstall the library if you did not edit the manifest: `pip install --force-reinstall simplibs-guide`.",
        ),
    )


_DESIGN_NOTES = """
# _raise_template_missing_error — a Listed Template Is Not There

## Purpose
The manifest promises a file the package lacks. Raised before any file of a new library is written, so that a
library is never left half made.
"""
