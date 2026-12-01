from .find_comment_lines import find_comment_lines
from .find_python_docstrings import find_python_docstrings
from .find_string_lines import find_string_lines
from .layout_python_code import layout_python_code


_DESIGN_NOTES = """
# Tools Sub-Package

## Purpose
The small steps that the code next to this folder calls. Nothing here leaves the library.

## Internal Components Registry

| Component                | Type     | Description                                                           |
| :----------------------- | :------- | :-------------------------------------------------------------------- |
| `find_comment_lines`     | Function | Find the lines that hold nothing but a comment.                       |
| `find_python_docstrings` | Function | Find the docstrings of a module, its classes and its functions.       |
| `find_string_lines`      | Function | Find the lines that lie inside a string that runs over several lines. |
| `layout_python_code`     | Function | Set the empty lines of the code that is left.                         |
"""
