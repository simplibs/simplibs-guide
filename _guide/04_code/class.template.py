# TEMPLATE of a class that keeps its logic in _methods/. Rules and reasons: README_GUIDE_CODE.md
# (chapter 6, section_code_classes.md). Save as <library>/<folder>/<ClassName>.py.
# Replace every <PLACEHOLDER>, keep only what the class needs, delete these comments.
from simplibs.validate import validate_call
# Outers
from .._common.helpers import <helper>
# Inners
from ._methods import <entry_function>


class <ClassName>:
    """<What the class is, in one or two sentences.>

    <How it is meant to be fed and used, if that is not obvious.>
    """

    # --- Attributes Type Annotations ---
    # (or use __slots__ = ("<attribute>", ...) where it makes sense)
    <attribute>: <type>

    def __init__(
        self,
        <param>: <type>,
    ) -> None:
        """<One line.>"""

        # 1. <Set the state>
        self.<attribute> = <param>

    @validate_call
    def <method>(
        self,
        <param>: <type>,
        *,
        _validate_call: bool = True,
    ) -> None:
        """<One sentence that stands alone.>

        Args:
            <param>: <Meaning and limits.>
            _validate_call: Reserved switch of `@validate_call`. False skips the validation of the
                arguments; trusted internal callers pass it.
        """

        # 1. Hand the work to the function in _methods/, with the state as arguments
        <entry_function>(
            <param>=<param>,
            <state>=self.<attribute>,
        )


_DESIGN_NOTES = """
# <ClassName> — <a short phrase>

## Purpose
<What the class is for.>

## State
| Attribute     | Type     | Role                 |
| :------------ | :------- | :------------------- |
| `<attribute>` | `<type>` | <What it holds.>     |

## Behaviour Lives in Plain Functions
<Why the class holds so little: the logic is in _methods/, testable without building the object.>
"""
