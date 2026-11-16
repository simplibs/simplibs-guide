# TEMPLATE of a raise_… and of a validate_… function. Rules and reasons: README_GUIDE_CODE.md (chapter 7.4,
# section_code_validation_exceptions.md). One function per file, in a _validations/ folder.
# Save as <library>/<folder>/_validations/raise_<error>.py or validate_<param>_is_<what>.py.
# Keep one of the two parts, replace every <PLACEHOLDER>, delete these comments.

# ---------------------------------------------------------------- raise_<error>.py
from typing import NoReturn
from simplibs.exception import ParamError


def raise_<error>(
    <value>: <type>,
) -> NoReturn:
    """<One line: what error is raised.>

    Args:
        <value>: <The value that failed.>

    Raises:
        ParamError: Always (also catchable as `<ValueError | TypeError>`).
    """

    # 1. <Put together what is specific to the case>
    problem = f"<what is wrong>"

    # 2. Raise the card
    raise ParamError(
        error_name="<NAME>_ERROR",
        label="<what was checked>",
        value=<value>,
        expected="<what was expected>",
        problem=problem,
        how_to_fix=("<A step that helps.>", "<Another step.>"),
        exception=<ValueError | TypeError>,
    )


_DESIGN_NOTES = """
# raise_<error> — <a short phrase>

## Purpose
<When it is raised, and what the card says.>
"""


# ---------------------------------------------------------------- validate_<param>_is_<what>.py
from typing import Any
# Inners
from .raise_<error> import raise_<error>


def validate_<param>_is_<what>(
    <value>: Any,
) -> None:
    """<One line: what is checked.>

    Args:
        <value>: <The value to check.>

    Raises:
        ParamError: If <the value is not fine>.
    """

    # 1. Quick guard for the happy path
    if <condition that is fine>:
        return

    # 2. Build the error
    raise_<error>(<value>)


_DESIGN_NOTES = """
# validate_<param>_is_<what> — <a short phrase>

## Purpose
<What it relates to, and which problem it solves.>
"""
