from typing import Final


PENDING_STATUS: Final[str] = "pending"
"""The only value of the key `status`: the template is not written yet and the generator skips the entry."""


_DESIGN_NOTES = """
# PENDING_STATUS — a Template That Is Not Written Yet

## Purpose
`status = "pending"` in the manifest marks a template whose file does not exist yet. The loader and the validation
both need the word, so it stands in one place.
"""
