from typing import NoReturn
# Outers
from ....exceptions import GuideError


def _raise_manifest_entry_error(
    entry_label: str,
    problem: str,
    expected: str,
) -> NoReturn:
    """Raise the error for a section or an entry of the manifest that breaks a rule.

    Args:
        entry_label: What failed: the `target` of the entry, or the name of the section.
        problem: One short clause: what is wrong, for example `the kind is unknown`.
        expected: What the rule asks for.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_MANIFEST_ENTRY_ERROR",
        what=f"MANIFEST.toml breaks a rule: {problem}.",
        value=entry_label,
        expected=expected,
        how_to_fix=(
            "The rules are written at the top of `MANIFEST.toml`; fix the entry named above.",
            "Reinstall the library if you did not edit the file: `pip install --force-reinstall simplibs-guide`.",
        ),
    )


_DESIGN_NOTES = """
# _raise_manifest_entry_error — One Error for Every Broken Rule

## Purpose
All the rules of the manifest end in one error code, because the way out is the same: read the rules at the top of
the file and fix the named entry. The clause `problem` says which rule it was.
"""
