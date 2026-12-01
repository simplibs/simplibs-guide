# Inners
from .build_error_message import build_error_message


_DESIGN_NOTES = """
# Helpers Sub-Package

## Purpose
Internal helpers of the error. Nothing here leaves the library.

## Internal Components Registry

| Component             | Type     | Description                                           |
| :-------------------- | :------- | :---------------------------------------------------- |
| `build_error_message` | Function | Puts the parts of an error together into its text.    |
"""
