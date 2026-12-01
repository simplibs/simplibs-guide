from pathlib import Path
# Inners
from ._constants import PENDING_STATUS
from ._helpers import read_manifest_file
from ._validations import validate_manifest_data
from .find_templates_root import find_templates_root
from .types import Manifest


def load_manifest(
    templates_root: Path | None = None,
) -> Manifest:
    """Read and check `MANIFEST.toml` and return the active entries.

    Args:
        templates_root: The folder that holds `MANIFEST.toml`; `None` for the templates of the installed package.

    Returns:
        The tokens, the templates and the folders; an entry with `status = "pending"` is not among them.

    Raises:
        GuideError: If the manifest is missing, cannot be read, or an entry breaks its rules.
    """

    # 1. Where the manifest lies
    root = templates_root if templates_root is not None else find_templates_root()

    # 2. Read it and check everything before anything is used
    data = read_manifest_file(root / "MANIFEST.toml")
    validate_manifest_data(data, root)

    # 3. Only the active entries go on
    return {
        "tokens": list(data["tokens"]),
        "templates": [dict(entry) for entry in data["template"] if entry.get("status") != PENDING_STATUS],
        "folders": [entry["target"] for entry in data.get("folder", [])],
    }


_DESIGN_NOTES = """
# load_manifest — the List the Generator Works From

## Purpose
Turns the file into the three lists of `Manifest`, after every entry was checked. A broken manifest stops here, with
a message, and not halfway through writing a library.

## Pending Entries
A tool whose template is not written yet is listed with `status = "pending"`. It is checked for its shape, but its
source may be missing, and it does not reach the result. Removing the key turns the tool on; no code changes.

## `templates_root`
The commands call it without an argument. A test passes the folder of a small manifest of its own.
"""
