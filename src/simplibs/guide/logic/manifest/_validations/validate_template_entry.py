from pathlib import Path
# Outers
from .._helpers import PENDING_STATUS, TEMPLATE_KINDS
# Inners
from .raise_manifest_entry_error import raise_manifest_entry_error
from .raise_template_missing_error import raise_template_missing_error
from .validate_relative_path import validate_relative_path


def validate_template_entry(
    entry: object,
    templates_root: Path,
) -> None:
    """Check one `[[template]]` entry.

    Args:
        entry: The entry as it stands in the TOML.
        templates_root: The folder the sources are relative to.

    Raises:
        GuideError: If the entry breaks a rule of the manifest, or its source of an active entry is missing.
    """

    # 1. An entry is a table
    if not isinstance(entry, dict):
        raise_manifest_entry_error(repr(entry), "a `[[template]]` entry is not a table", "a table with `target` and `kind`")

    # 2. The target is a safe path
    label = str(entry.get("target", "?"))
    validate_relative_path(label, "target", entry.get("target"))

    # 3. The status is the one known value, or there is none
    status = entry.get("status")
    if status is not None and status != PENDING_STATUS:
        raise_manifest_entry_error(label, "the `status` is unknown", f"`{PENDING_STATUS}`, or no `status` key")

    # 4. The kind is one of the known kinds
    kind = entry.get("kind")
    if not isinstance(kind, str) or kind not in TEMPLATE_KINDS:
        raise_manifest_entry_error(label, "the `kind` is unknown", "one of " + ", ".join(f"`{name}`" for name in sorted(TEMPLATE_KINDS)))

    # 5. A pending entry may lack its source; the rest of the rules do not apply to it yet
    if status == PENDING_STATUS:
        return

    # 6. The kind `empty` has no source, every other kind has one that exists
    if kind == "empty":
        if "source" in entry:
            raise_manifest_entry_error(label, "an `empty` entry has a `source`", "no `source` key for the kind `empty`")
        return
    validate_relative_path(label, "source", entry.get("source"))
    if not (templates_root / entry["source"]).is_file():
        raise_template_missing_error(entry["source"])


_DESIGN_NOTES = """
# validate_template_entry — the Rules of One Entry

## Purpose
The order of the steps is the order a person would fix them: the shape, the target, the status, the kind, and only
then the source on the disk, which is the most expensive check.

## Pending
After step 4 a pending entry returns. Its target and kind must be right, so that switching it on is only removing
the key, but its template does not have to exist yet.
"""
