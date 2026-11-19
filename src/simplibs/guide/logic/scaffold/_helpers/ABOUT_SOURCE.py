from typing import Final


ABOUT_SOURCE: Final[str] = "files/ABOUT_SIMPLIBS.md.tmpl"
"""The template, relative to the templates folder, whose whole content is the token `ABOUT`."""


_DESIGN_NOTES = """
# ABOUT_SOURCE — the One Template That Is Not in the Manifest

## Purpose
The about text is not a file of the library: it is the content of the token `ABOUT`, which the README template
contains. So it is read from its own place and is not listed in `MANIFEST.toml`.
"""
