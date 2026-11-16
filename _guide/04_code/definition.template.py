# TEMPLATE of a definition file. Rules and reasons: README_GUIDE_CODE.md (chapters 3.4 and 8).
# Keep the one variant that fits, replace every <PLACEHOLDER>, delete the rest and these comments.
# Variants: A) annotation, B) action, C) constant or preset, D) a plain composition without notes.

# ---------------------------------------------------------------- A) <library>/annotations/<TypeName>.py
from typing import Annotated
from simplibs.rules import <rule>

<TypeName> = Annotated[<type>, <rule>]
"""<What the type is, and what it accepts. This is what the hover shows.>

- `<value>`: <meaning>.
- <another case>: <meaning>.
"""


_DESIGN_NOTES = """
# <TypeName> — <a short phrase>

## Purpose
<What it is for, and where it is used.>

## 1. <The decision it carries>
<Why it is built this way.>
"""


# ---------------------------------------------------------------- B) <library>/actions/<domain>/<ActionName>.py
from simplibs.actions import create_action
# Outers
from ...logic.<domain> import <function_name>

<ActionName> = create_action(
    <function_name>,
    main_param="<param>",
    class_name="<ActionName>",
)
"""Action wrapping `<function_name>` — <what it does with the value that flows in>."""


_DESIGN_NOTES = """
# <ActionName> — Action Over `<function_name>`

## Purpose
<A use in one line.>

## Shape
Main input: `<param>`. <What flows in>, <what comes out>. Sibling of `<OtherAction>` (<what flows there>).

## Changes the Disk
This action writes, copies, moves or deletes.   (only when it does)
"""


# ---------------------------------------------------------------- C) <library>/constants/<NAME>.py  (or presets/)
from typing import Final

<NAME>: Final[<type>] = <value>
"""<What the value is.>"""


_DESIGN_NOTES = """
# <NAME> — <a short phrase>

## Purpose
<What it is for, and how it is used.>
"""


# ---------------------------------------------------------------- D) a plain composition: docstring only, no notes
from typing import Annotated
from simplibs.rules import <rule>

<type_name> = Annotated[<type>, <rule>]
"""<Validated type for ... >

Init Params:
    (no parameters)

Validation pipeline:
    1. <First condition.>
    2. <Second condition.>

Example:
    @validate_call
    def process(data: <type_name>): ...
"""
