from .strip_python_source import strip_python_source


_DESIGN_NOTES = """
# Create Bare Batch Sub-Package

## Purpose
The parts of `create_bare_batch`, which only it uses. Nothing here leaves the library.

## Internal Components Registry

| Component             | Type     | Description                                                                 |
| :-------------------- | :------- | :-------------------------------------------------------------------------- |
| `strip_python_source` | Function | Strip the comments, the docstrings and the design notes from Python source. |
| `_tools`              | Folder   | The small steps used here; not exported.                                    |
"""
