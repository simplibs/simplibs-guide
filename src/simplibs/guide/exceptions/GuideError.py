# Inners
from ._helpers import build_error_message


class GuideError(Exception):
    """The error of `simplibs-guide`: a plain message that says what happened and what to do next.

    The text holds the code of the error, what happened, the value that failed, what was expected
    and the steps that help. The commands print it as it is.
    """

    # --- Attributes Type Annotations ---
    error_name: str
    what: str
    value: object
    expected: str | None
    how_to_fix: tuple[str, ...]

    def __init__(
        self,
        error_name: str,
        what: str,
        *,
        value: object = None,
        expected: str | None = None,
        how_to_fix: tuple[str, ...] = (),
    ) -> None:
        """Build the error and its text.

        Args:
            error_name: The code of the error, `UPPER_SNAKE_CASE`, such as `GUIDE_NAMES_INVALID_NAME_ERROR`.
            what: One sentence: what happened.
            value: The value that failed; `None` when there is none to show.
            expected: What was expected.
            how_to_fix: Steps that help, one sentence each.
        """

        # 1. The parts stay on the error, so that a test can compare them
        self.error_name = error_name
        self.what = what
        self.value = value
        self.expected = expected
        self.how_to_fix = how_to_fix

        # 2. The text is made once, from the parts
        super().__init__(build_error_message(error_name, what, value, expected, how_to_fix))


_DESIGN_NOTES = """
# GuideError — a Plain Error That Advises

## Purpose
The one error of `simplibs-guide`. A command that fails raises it, and `run_cli` prints its text and returns 1.

## State

| Attribute    | Type                | Role                                              |
| :----------- | :------------------ | :------------------------------------------------ |
| `error_name` | `str`               | The code of the error, one token, easy to search. |
| `what`       | `str`               | What happened, in one sentence.                   |
| `value`      | `object`            | The value that failed, or `None`.                 |
| `expected`   | `str \\| None`       | What was expected.                                |
| `how_to_fix` | `tuple[str, ...]`   | Steps that help.                                  |

## Why Its Own Class
The library has no dependency, so it cannot use the card of `simplibs-exception`. The message keeps the same idea
(what happened, the value, what was expected, how to fix it), only as plain text. The parts also stay as attributes,
so a test checks `error.error_name` and not a sentence.

## Why No Subclasses
A command only needs to know that the library failed and to print why. The code in `error_name` tells the cases apart.
"""
