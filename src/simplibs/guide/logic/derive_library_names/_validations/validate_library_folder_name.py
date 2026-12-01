import keyword
# Outers
from .._constants import LIBRARY_PREFIX, NAME_PATTERN
# Inners
from ._raise_invalid_name_error import _raise_invalid_name_error
from ._raise_keyword_name_error import _raise_keyword_name_error
from ._raise_missing_prefix_error import _raise_missing_prefix_error


def validate_library_folder_name(
    folder_name: str,
) -> None:
    """Check the name of a library folder against the rules of the name.

    Args:
        folder_name: The name of the folder, `simplibs-<name>`.

    Raises:
        GuideError: If the value is not a text, the prefix is missing, the name is not valid, or `IMPORT` is a Python keyword.
    """

    # 1. The prefix
    if not isinstance(folder_name, str) or not folder_name.startswith(LIBRARY_PREFIX):
        _raise_missing_prefix_error(folder_name)

    # 2. The shape of the name after the prefix
    name = folder_name[len(LIBRARY_PREFIX):]
    if not NAME_PATTERN.fullmatch(name):
        _raise_invalid_name_error(name)

    # 3. The import name must not be a keyword
    import_name = name.replace("-", "_")
    if keyword.iskeyword(import_name):
        _raise_keyword_name_error(name, import_name)


_DESIGN_NOTES = """
# validate_library_folder_name — Which Rule the Name Broke

## Purpose
Runs only after the fast path of `derive_name_tokens` failed, so it always ends in an error. It goes through the
rules in the order a person would fix them: the prefix, the shape, the keyword. The first failure is raised. A value
that is not a text counts as a missing prefix.
"""
