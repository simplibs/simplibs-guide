from typing import TypedDict


class ScaffoldPlan(TypedDict):
    """What `plan_scaffold` returns: everything a new library will get, not yet written.

    Keys:
        folders: The folders that are made although no file lies in them, relative to the library folder, written with `/`.
        files: The files in the order of the manifest: the path relative to the library folder (with `/`) and the whole content in bytes.
    """

    folders: list[str]
    files: dict[str, bytes]


_DESIGN_NOTES = """
# ScaffoldPlan — the Whole Library in Memory

## Purpose
The content of every file is in the plan, already with the tokens filled in. A command can count, list or show it
and the writing needs no templates any more.

## Why Bytes
A `copy` file must be the template byte for byte, and bytes keep the line ends as they are (LF, by the guide).
Text would be changed by the platform when it is written.
"""
