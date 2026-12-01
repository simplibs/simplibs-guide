import keyword
# Inners
from ._constants import LIBRARY_PREFIX, NAME_PATTERN
from ._validations import validate_library_folder_name


def derive_name_tokens(folder_name: str) -> dict[str, str]:
    """Turn the name of a library folder into the three shapes of its name.

    Args:
        folder_name: The name of the folder, `simplibs-<name>`, for example `simplibs-extractor-html`.

    Returns:
        The tokens `NAME` (`extractor-html`), `IMPORT` (`extractor_html`) and `UPPER` (`EXTRACTOR_HTML`).

    Raises:
        GuideError: If the folder name is not a text, does not start with `simplibs-`, if the name breaks the rules of the name,
            or if `IMPORT` is a Python keyword.
    """

    # 1. A name that follows every rule needs no more checking; the detailed checks run only after it failed
    is_text = isinstance(folder_name, str)
    name = folder_name[len(LIBRARY_PREFIX):] if is_text else ""
    if not (
        is_text
        and folder_name.startswith(LIBRARY_PREFIX)
        and NAME_PATTERN.fullmatch(name)
        and not keyword.iskeyword(name.replace("-", "_"))
    ):
        validate_library_folder_name(folder_name)

    # 2. The three shapes of the one name
    import_name = name.replace("-", "_")
    return {"NAME": name, "IMPORT": import_name, "UPPER": import_name.upper()}


_DESIGN_NOTES = """
# derive_name_tokens — One Name, Three Shapes

## Purpose
The generator is given only the folder; `NAME`, `IMPORT` and `UPPER` follow from it, so that no one types the same
name three times and no spelling can differ between the files.

## The Fast Path
The chain of conditions in step 1 is the whole check of a good name. A bad one falls through to
`validate_library_folder_name`, which says which rule it broke, so the cost of the message is paid only on an error.

## A Value That Is Not a Text
It is the same mistake as a missing prefix: nothing in it starts with `simplibs-`. `is_text` keeps the `TypeError` of a
slice away, and the error says what was given.

## Why a `dict`
The tokens go to the templates by their names (`@@NAME@@`), and a `dict` is exactly that. A class would only carry
the same three words.
"""
