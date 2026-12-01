from .matches_glob import matches_glob


_DESIGN_NOTES = """
# Tools Sub-Package

## Purpose
The small steps that the code next to this folder calls. Nothing here leaves the library.

## Internal Components Registry

| Component      | Type     | Description                                                           |
| :------------- | :------- | :-------------------------------------------------------------------- |
| `matches_glob` | Function | Tell whether a path matches a pattern written with `*`, `?` and `**`. |
"""
