from pathlib import Path
from typing import NoReturn
# Outers
from .....exceptions import GuideError


def raise_manifest_missing_error(
    manifest_path: Path,
) -> NoReturn:
    """Raise the error for a manifest file that does not exist.

    Args:
        manifest_path: The path where the manifest was looked for.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_MANIFEST_MISSING_ERROR",
        what="The file MANIFEST.toml of the templates does not exist.",
        value=str(manifest_path),
        expected="`MANIFEST.toml` in the folder `templates/` of the package `simplibs.guide`",
        how_to_fix=(
            "Reinstall the library: `pip install --force-reinstall simplibs-guide`.",
            "In a clone of the repository, check that `src/simplibs/guide/templates/MANIFEST.toml` is there.",
        ),
    )


_DESIGN_NOTES = """
# raise_manifest_missing_error — the Package Lacks Its Manifest

## Purpose
Raised when the file is not where the package says. It means a damaged installation or a wrong clone, not a wrong
command, so the steps point to the installation.
"""
