from .ScaffoldPlan import ScaffoldPlan
from .ScaffoldReport import ScaffoldReport


_DESIGN_NOTES = """
# Types Sub-Package

## Purpose
The types that leave this domain: they appear in the signatures of its functions.

## Internal Components Registry

| Component        | Type | Description                                                                       |
| :--------------- | :--- | :-------------------------------------------------------------------------------- |
| `ScaffoldPlan`   | Type | What `plan_scaffold` returns: everything a new library will get, not yet written. |
| `ScaffoldReport` | Type | What `write_scaffold` did, or would do with `dry_run`.                            |
"""
