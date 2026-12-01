from pathlib import Path
from typing import NoReturn
# Outers
from .....exceptions import GuideError


def raise_manifest_unreadable_error(
    manifest_path: Path,
    reason: str,
) -> NoReturn:
    """Raise the error for a manifest file that cannot be read as TOML.

    Args:
        manifest_path: The path of the manifest.
        reason: What the reader said.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the reason and the way out
    raise GuideError(
        error_name="GUIDE_MANIFEST_UNREADABLE_ERROR",
        what=f"The file MANIFEST.toml cannot be read: {reason}.",
        value=str(manifest_path),
        expected="a valid TOML file in UTF-8",
        how_to_fix=(
            "Open the file and fix the line that the reader names.",
            "Reinstall the library if you did not edit the file: `pip install --force-reinstall simplibs-guide`.",
        ),
    )


_DESIGN_NOTES = """
# raise_manifest_unreadable_error — the File Is There but Broken

## Purpose
Carries the reason of the TOML reader, which already names the line, so the message does not guess.
"""
