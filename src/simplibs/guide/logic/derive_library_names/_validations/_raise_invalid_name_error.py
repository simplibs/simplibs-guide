from typing import NoReturn
# Outers
from ....exceptions import GuideError


def _raise_invalid_name_error(
    name: str,
) -> NoReturn:
    """Raise the error for a name that breaks the rules of the name.

    Args:
        name: The part of the name after `simplibs-`.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the rules
    raise GuideError(
        error_name="GUIDE_NAMES_INVALID_NAME_ERROR",
        what="The name of the library breaks the rules of the name.",
        value=name,
        expected="lowercase letters and digits, words joined by single hyphens, beginning with a letter (`extractor-html`)",
        how_to_fix=(
            "Write the name in lowercase and join the words with a hyphen, not with an underscore or a dot.",
            "Begin with a letter, and do not end with a hyphen.",
        ),
    )


_DESIGN_NOTES = """
# _raise_invalid_name_error — the Name Cannot Be Turned Back

## Purpose
With a hyphen as the only separator the way from `NAME` to `IMPORT` can be reversed; an underscore or a dot in the
name would make two libraries of the same import. The rules are in the structure guide, chapter 2.
"""
