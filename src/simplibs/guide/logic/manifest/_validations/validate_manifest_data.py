from pathlib import Path
# Inners
from .raise_manifest_entry_error import raise_manifest_entry_error
from .validate_folder_entry import validate_folder_entry
from .validate_template_entry import validate_template_entry


def validate_manifest_data(
    data: dict[str, object],
    templates_root: Path,
) -> None:
    """Check the whole manifest: its sections, every entry, and that no target is written twice.

    Args:
        data: The content of `MANIFEST.toml` as it stands in the TOML.
        templates_root: The folder the sources are relative to.

    Raises:
        GuideError: If a section is missing or has the wrong shape, an entry breaks a rule, or a target repeats.
    """

    # 1. The tokens are a table of names in capitals
    tokens = data.get("tokens")
    if not isinstance(tokens, dict) or not tokens or not all(name.isalpha() and name.isupper() for name in tokens):
        raise_manifest_entry_error("[tokens]", "the section `[tokens]` is missing or has a name that is not in capitals", "a table whose keys are names in capitals, such as `NAME`")

    # 2. The templates are a list with something in it; the folders may be missing
    templates = data.get("template")
    if not isinstance(templates, list) or not templates:
        raise_manifest_entry_error("[[template]]", "there is no `[[template]]` entry", "at least one `[[template]]` entry")
    folders = data.get("folder", [])
    if not isinstance(folders, list):
        raise_manifest_entry_error("[[folder]]", "`folder` is not a list of entries", "`[[folder]]` entries")

    # 3. Every entry follows its rules
    for entry in templates:
        validate_template_entry(entry, templates_root)
    for entry in folders:
        validate_folder_entry(entry)

    # 4. No target is written twice (the pending ones count: they will be active one day)
    seen: set[str] = set()
    for entry in [*templates, *folders]:
        target = entry["target"]
        if target in seen:
            raise_manifest_entry_error(target, "the `target` is listed twice", "every target once")
        seen.add(target)


_DESIGN_NOTES = """
# validate_manifest_data — the Whole File at Once

## Purpose
Checks everything before the generator writes the first file. A failure in the middle of writing would leave half a
library on the disk, so the manifest has to be proven good first.

## Duplicate Targets
Two entries with one target would make the second silently skip or overwrite the first. The pending entries are
counted too, so that switching one on cannot create a clash that was not there before.
"""
