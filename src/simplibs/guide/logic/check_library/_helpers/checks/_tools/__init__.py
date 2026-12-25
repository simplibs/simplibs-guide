from .get_project_table import get_project_table
from .get_table import get_table
from .read_heading_anchors import read_heading_anchors
from .read_markdown_links import read_markdown_links
from .resolve_link import resolve_link
from .scan_texts import scan_texts


_DESIGN_NOTES = """
# Tools Sub-Package

## Purpose
The small steps that the code next to this folder calls. Nothing here leaves the library.

## Internal Components Registry

| Component              | Type     | Description                                                                         |
| :--------------------- | :------- | :---------------------------------------------------------------------------------- |
| `get_project_table`    | Function | Take the table `[project]` from the data of `pyproject.toml`.                       |
| `get_table`            | Function | Take a nested table from the data of `pyproject.toml`.                              |
| `read_heading_anchors` | Function | Read the anchors that a Markdown page offers to a link.                             |
| `read_markdown_links`  | Function | Read the targets of the Markdown links of a text.                                   |
| `_read_prose_lines`    | Function | Cut the lines of a Markdown text that are not in a fenced code block. Not exported. |
| `resolve_link`         | Function | Turn the target of a link into the place it points to inside the library.           |
| `scan_texts`           | Function | Search the texts for a pattern and make one finding for each file that holds it.    |
| `_slugify_heading`     | Function | Turn the text of a heading into the anchor that GitHub gives it. Not exported.      |
"""
