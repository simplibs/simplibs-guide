# TEMPLATE of a logic file with an external function. Rules and reasons: README_GUIDE_CODE.md
# (chapters 3, 4, 5, 7). Save as <library>/logic/<domain>/<function_name>.py.
# Replace every <PLACEHOLDER>, keep only what the function needs, delete these comments.
from simplibs.validate import validate_call
# Outers
from ..<package> import <Name>
from .._common.helpers import <helper>
# Inners
from ._helpers import <helper>


@validate_call
def <function_name>(
    <param>: <type>,
    *,
    <option>: <type> = <default>,
) -> <type>:
    """<One sentence that stands alone: it is what the hover shows first.>

    Args:
        <param>: <Meaning and limits, not the type.>
        <option>: <Meaning and limits.>

    Returns:
        <What comes back.>

    Raises:
        <SpecificError>: <Only an error specific to the course of the code. ParamError from the
            validation of the arguments is written once in the README of the library.>
    """

    # 1. <What this step is for>
    <code>

    # 2. <What this step is for>
    <code>

    # 2.1 <A branch of step 2>
    <code>

    # 3. <The result>
    return <result>


_DESIGN_NOTES = """
# <function_name> — <a short phrase>

## Purpose
<What it is for, and what it returns.>

## <Why / Why Not / Relationship to ... : only what is worth keeping>
"""
