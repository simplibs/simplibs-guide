from typing import NoReturn
# Outers
from ....exceptions import GuideError


def _raise_keyword_name_error(
    name: str,
    import_name: str,
) -> NoReturn:
    """Raise the error for a name whose import name is a Python keyword.

    Args:
        name: The part of the name after `simplibs-`.
        import_name: The name with hyphens turned into underscores.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_NAMES_KEYWORD_NAME_ERROR",
        what=f"`simplibs.{import_name}` cannot be imported: `{import_name}` is a Python keyword.",
        value=name,
        expected="a name whose import name is not a Python keyword",
        how_to_fix=(
            "Choose another name, or make it longer (`async` becomes `async-tools`).",
        ),
    )


_DESIGN_NOTES = """
# _raise_keyword_name_error — a Keyword Cannot Be a Module

## Purpose
`from simplibs import async` is a syntax error, so a library with that import name could never be used.
"""
