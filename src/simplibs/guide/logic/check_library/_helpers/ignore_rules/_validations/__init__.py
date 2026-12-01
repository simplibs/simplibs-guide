from .validate_ignore_rules import validate_ignore_rules


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                           | Type     | Description                                                                                                |
| :---------------------------------- | :------- | :--------------------------------------------------------------------------------------------------------- |
| `_raise_check_ignore_invalid_error` | Function | Raise the error for a rule of `[tool.simplibs-guide.check]` that is not written as expected. Not exported. |
| `validate_ignore_rules`             | Function | Check that the rules of `[tool.simplibs-guide.check]` are written as expected.                             |
"""
