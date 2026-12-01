from .raise_about_missing_error import raise_about_missing_error
from .raise_unknown_token_error import raise_unknown_token_error


_DESIGN_NOTES = """
# Validations Sub-Package

## Purpose
The checks and the errors they raise, for the code next to this folder. Nothing here leaves the library.

## Internal Components Registry

| Component                   | Type     | Description                                                 |
| :-------------------------- | :------- | :---------------------------------------------------------- |
| `raise_about_missing_error` | Function | Raise the error for the about template that does not exist. |
| `raise_unknown_token_error` | Function | Raise the error for a token that is not on the list.        |
"""
