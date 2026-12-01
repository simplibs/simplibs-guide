from .BatchBuildReport import BatchBuildReport
from .BatchReport import BatchReport


_DESIGN_NOTES = """
# Types Sub-Package

## Purpose
The types that leave this domain: they appear in the signatures of its functions.

## Internal Components Registry

| Component          | Type | Description                                          |
| :----------------- | :--- | :--------------------------------------------------- |
| `BatchBuildReport` | Type | What `create_batch` did, or would do with `dry_run`. |
| `BatchReport`      | Type | What `write_batch` did, or would do with `dry_run`.  |
"""
