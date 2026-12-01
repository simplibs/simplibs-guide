from .encode_content import encode_content


_DESIGN_NOTES = """
# Write Batch Sub-Package

## Purpose
The parts of `write_batch`, which only it uses. Nothing here leaves the library.

## Internal Components Registry

| Component        | Type     | Description                                                 |
| :--------------- | :------- | :---------------------------------------------------------- |
| `encode_content` | Function | Turn the content of a file into the bytes that are written. |
"""
