import ast


def find_python_docstrings(
    tree: ast.Module,
) -> list[tuple[ast.Expr, bool]]:
    """Find the docstrings of a module, its classes and its functions.

    Args:
        tree: The parsed module.

    Returns:
        For each docstring, the statement that holds it and whether it is the only statement of a class or function (then its body would be empty without it).
    """

    # 1. A docstring is a string that is the first statement of a module, class or function, in whatever quotes
    found: list[tuple[ast.Expr, bool]] = []
    for owner in ast.walk(tree):
        if not isinstance(owner, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)) or not owner.body:
            continue
        first = owner.body[0]
        if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) and isinstance(first.value.value, str):
            found.append((first, len(owner.body) == 1 and not isinstance(owner, ast.Module)))

    return found


_DESIGN_NOTES = """
# find_python_docstrings - What the Parser Calls a Docstring

## Purpose
Only a real docstring is removed from bare code. Any other string, even a triple-quoted one (a template, a fixture, a batch in a test), is data of the program and stays. The parser is
what tells them apart, so the quotes of the string do not matter: triple single quotes and triple double quotes are the same.
"""
