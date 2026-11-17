import tomllib
from pathlib import Path
# Outers
from .._validations import raise_manifest_missing_error, raise_manifest_unreadable_error


def read_manifest_file(
    manifest_path: Path,
) -> dict[str, object]:
    """Read the manifest file as TOML.

    Args:
        manifest_path: The path of `MANIFEST.toml`.

    Returns:
        The content of the file as it stands in the TOML, not yet checked.

    Raises:
        GuideError: If the file does not exist or cannot be read as TOML.
    """

    # 1. A missing file has its own message
    if not manifest_path.is_file():
        raise_manifest_missing_error(manifest_path)

    # 2. Anything else that goes wrong while reading is one error with the reason
    try:
        with manifest_path.open("rb") as file:
            return tomllib.load(file)
    except (tomllib.TOMLDecodeError, UnicodeDecodeError, OSError) as error:
        raise_manifest_unreadable_error(manifest_path, str(error))


_DESIGN_NOTES = """
# read_manifest_file — Reading Only

## Purpose
Gets the content of the file and nothing more. What the content means is checked by `validate_manifest_data`.
"""
