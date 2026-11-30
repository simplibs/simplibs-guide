import ast
import tokenize
# Inners
from .find_comment_lines import find_comment_lines
from .find_python_docstrings import find_python_docstrings
from .find_string_lines import find_string_lines
from .layout_python_code import layout_python_code


def strip_python_source(
    text: str,
) -> str:
    """Strip the comments, the docstrings and the design notes from Python source.

    Args:
        text: The Python source, with LF as the line end.

    Returns:
        The code that is left, with the empty lines set by `layout_python_code`; an empty text when nothing is left.

    Raises:
        ValueError: If the text is not Python that can be parsed.
    """

    # 1. A BOM at the start (some editors write one) is not Python and not code to read: it goes first
    text = text.removeprefix("\ufeff")

    # 2. Only Python can be stripped: when the parser or the tokenizer says it is not, the caller leaves the file out
    try:
        tree = ast.parse(text)
        comment_rows = find_comment_lines(text)
    except (SyntaxError, tokenize.TokenError) as error:
        raise ValueError(str(error)) from error

    lines = text.split("\n")
    dropped: set[int] = set(comment_rows)
    replaced: dict[int, str] = {}

    # 3. A docstring goes; where it was the only statement, or shares its line with code, `...` stands in its place
    for expression, only_statement in find_python_docstrings(tree):
        first, last = expression.lineno, expression.end_lineno or expression.lineno
        before = lines[first - 1].encode("utf-8")[: expression.col_offset].decode("utf-8")
        after = lines[last - 1].encode("utf-8")[expression.end_col_offset or 0 :].decode("utf-8")
        dropped.update(range(first, last + 1))
        # Code before it, or code after it on its line (behind a `;`): the line stays and the dots stand in its place; a comment after it is no code
        shares_line = bool(before.strip()) or (bool(after.strip()) and not after.lstrip().startswith("#"))
        if shares_line or only_statement:
            replaced[first] = f"{before}...{after}"
            dropped.discard(first)

    # 4. The block `_DESIGN_NOTES = """..."""` goes whole
    for node in tree.body:
        targets = node.targets if isinstance(node, ast.Assign) else [node.target] if isinstance(node, ast.AnnAssign) else []
        if any(isinstance(target, ast.Name) and target.id == "_DESIGN_NOTES" for target in targets):
            dropped.update(range(node.lineno, (node.end_lineno or node.lineno) + 1))

    # 5. What is left, with the empty lines set
    rows = [(row, replaced.get(row, line)) for row, line in enumerate(lines, 1) if row not in dropped]
    return "\n".join(layout_python_code(rows, find_string_lines(tree), tree))


_DESIGN_NOTES = """
# strip_python_source - Code Without the Words Around It

## Purpose
The text of bare code for an AI, to save credit: the comment lines, the docstrings and the block `_DESIGN_NOTES` are removed, and nothing else is changed, not even a name. It is lossy on purpose.

## Why the Parser
The three removals are simple to say and hard to do by text: a docstring is not every triple-quoted string (a template or a fixture is data), triple quotes can stand inside an ordinary string, a `#` can stand inside
a string, and a function whose body was only a docstring would be left without a body. The standard library (`ast`, `tokenize`) knows all of it, and it is not a dependency: the script of the library has the same
code in one file with only the standard library.

## The BOM
A file saved with a BOM would not parse, and it would be left out as not Python. The BOM is dropped before the parsing: the code is for reading, and the BOM is not part of it.

## What Stands in the Place of a Docstring
Where a docstring was the only statement of a function or a class, stood on the line of the `def` itself, or had code after it on its line (behind a `;`), `...` stands there, so the code that is left still reads as code and nothing after the docstring is lost. A comment after the docstring is not code and does not count.
"""
