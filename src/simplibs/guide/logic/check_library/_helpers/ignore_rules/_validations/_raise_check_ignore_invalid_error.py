from typing import NoReturn
# Outers
from ......exceptions import GuideError


def _raise_check_ignore_invalid_error(
    problem: str,
    value: object,
) -> NoReturn:
    """Raise the error for a rule of `[tool.simplibs-guide.check]` that is not written as expected.

    Args:
        problem: What is wrong, as a phrase that goes into the sentence.
        value: The part of the file that is wrong.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out
    raise GuideError(
        error_name="GUIDE_CHECK_IGNORE_INVALID_ERROR",
        what=f"The rules of `[tool.simplibs-guide.check]` in `pyproject.toml` are not valid: {problem}.",
        value=value,
        expected="an array of tables, each with a `path` (a pattern such as `docs/**`) and a `reason`",
        how_to_fix=(
            "Write each rule as `[[tool.simplibs-guide.check.ignore]]` with a `path` and a `reason`.",
            "A `path` is relative to the library folder and is written with `/`; `*` stands for a part of a name and `**` for any folders.",
        ),
    )


_DESIGN_NOTES = """
# _raise_check_ignore_invalid_error — a Rule That Cannot Be Read

## Purpose
One error for every way a rule can be wrong; the `problem` says which. The check stops, because a rule that is read wrong could leave a file out
that should be searched.
"""
