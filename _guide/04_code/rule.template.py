# TEMPLATE of a Rule class. Rules and reasons: README_GUIDE_CODE.md (chapter 8.1).
# Save as <library>/rules/<group>/<RuleName>.py (the file is named after the class).
# Replace every <PLACEHOLDER>, keep only what the rule needs, delete these comments.
from typing import Any
from simplibs.exception import ValidationError
from simplibs.rules import Rule
# Outers
from .._validations import validate_<param>_is_<what>


class <RuleName>(Rule):
    """<One line: what must hold.>

    Rule:
        <The condition, as plain as possible.>

    Example:
        validate(value, <RuleName>(<args>))
    """

    __slots__ = ("<attribute>",)  # an empty tuple when the rule has no attribute

    # ----------------------------------------------------------------------
    # Constructor initialization   (only when the rule has parameters)
    # ----------------------------------------------------------------------
    def __init__(self, <param>: <type>) -> None:

        # 1. Parameter validation: conditions first, validate_* under them
        if (
            not <condition>
        ):
            validate_<param>_is_<what>(<param>)

        # 2. Parameter assignment
        self.<attribute> = <param>

    # ----------------------------------------------------------------------
    # Rule definition
    # ----------------------------------------------------------------------
    def is_valid(self, value: Any) -> bool:

        # 1. <What is checked>
        return <expression>

    # ----------------------------------------------------------------------
    # Description definition
    # ----------------------------------------------------------------------
    def describe(self) -> str:

        # 1. <A short noun phrase that reads well when rules are joined>
        return "<phrase>"

    # ----------------------------------------------------------------------
    # Exception definition
    # ----------------------------------------------------------------------
    def build_exception(
        self,
        value: Any,
        value_name: str | None = None,
        context: str | None = None,
    ) -> Exception:

        # 1. Prepare data
        problem = f"Value {value!r} <what is wrong>."
        how_to_fix = "<What helps.>"
        exception_type = <TypeError | ValueError>

        # 2. Build the exception
        return ValidationError(
            error_name="<NAME>_ERROR",
            label=value_name,
            expected="<what was expected>",
            value=value,
            problem=problem,
            context=context,
            how_to_fix=how_to_fix,
            exception=exception_type,
        )


_DESIGN_NOTES = """
# <RuleName> — <a short phrase>

## Purpose
<What the rule validates, and why.>

## 1. Execution Rationale & Safeguards
<Why the check is written this way.>

## 2. Exception Card Design
<Which error, which exception= class, what the fix says.>

## 3. Description
<Why describe() reads as it does.>
"""
