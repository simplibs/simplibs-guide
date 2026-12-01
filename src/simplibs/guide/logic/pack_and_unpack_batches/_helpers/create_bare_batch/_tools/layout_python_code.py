import ast


def layout_python_code(
    rows: list[tuple[int, str]],
    protected: set[int],
    tree: ast.Module,
) -> list[str]:
    """Set the empty lines of the code that is left.

    Args:
        rows: The lines that are left, each with its number in the original source.
        protected: The numbers of the lines that lie inside a string; they are never touched.
        tree: The parsed original module.

    Returns:
        The lines: no empty line except one after the imports and one before each function or class on the top level (never at the start).
    """

    # 1. The things that are left on the top level, by the line they start on (a decorator starts a function)
    def start(node: ast.stmt) -> int:
        return min([node.lineno, *(decorator.lineno for decorator in getattr(node, "decorator_list", []))])

    kept = {row for row, _ in rows}
    nodes = [node for node in tree.body if start(node) in kept]

    # 2. Where an empty line goes: before the first thing after the imports, and before every function or class that is not the first thing
    breaks: set[int] = set()
    imports = 0
    while imports < len(nodes) and isinstance(nodes[imports], (ast.Import, ast.ImportFrom)):
        imports += 1
    if 0 < imports < len(nodes):
        breaks.add(start(nodes[imports]))
    for position, node in enumerate(nodes):
        if position > 0 and isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            breaks.add(start(node))

    # 3. The empty lines go, except inside strings; the breaks are put back
    laid_out: list[str] = []
    for row, line in rows:
        if not line.strip() and row not in protected:
            continue
        if row in breaks and laid_out:
            laid_out.append("")
        laid_out.append(line)

    return laid_out


_DESIGN_NOTES = """
# layout_python_code - the Empty Lines of Bare Code

## Purpose
After the comments and docstrings are gone, the empty lines that were left around them make no sense. The layout is simple: none inside the code, one between the imports and the rest, one before
each function or class of the top level. A file with one function, as the files of the library are, has just the one after its imports.

## Strings
The empty lines inside a string are part of it (`find_string_lines`) and stay.
"""
