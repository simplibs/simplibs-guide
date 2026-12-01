from typing import TypedDict


class Manifest(TypedDict):
    """What `load_manifest` returns.

    Keys:
        tokens: The names of the tokens (`NAME`, `IMPORT`, …), in the order of the manifest.
        templates: The active entries; each holds `target` and `kind`, and `source` unless the kind is `empty`.
        folders: The targets of the folders the generator makes by itself.
    """

    tokens: list[str]
    templates: list[dict[str, str]]
    folders: list[str]


_DESIGN_NOTES = """
# Manifest — the Shape of the Result

## Purpose
One name for the three lists the generator and the check read, so that a key cannot be misspelled unnoticed.

## Why a `TypedDict`
The entries stay plain dictionaries, as they are in the TOML file, and the type only says which keys exist. A class
with methods would add nothing: the manifest holds data and has no behaviour of its own.
"""
