"""Run the examples of the READMEs and compare them with what the code really gives.

Usage (with the libraries installed, from the root of the repository):
    python _review/verify_readme_examples.py README.md docs

What is checked: every ```python block, as one program per file (the blocks of a file share names).
A statement with a trailing comment  `# -> <python literal>`  is evaluated and its value compared with the literal;
the text after three or more spaces is a human remark and is ignored.  `# -> raises: ...` expects an exception.
Skipped: blocks with a `def`, a `class` or an annotated assignment (the "Under the hood" code),
and every statement without a `# -> ` mark that cannot run (a folder that does not exist, ...).
Warnings are collected, not shown.
"""
import ast
import re
import sys
import warnings
from pathlib import Path

FENCE = re.compile(r"^```python\n(.*?)^```", re.S | re.M)
MARK = re.compile(r"#\s*->\s*(.*)$")


def expected_of(line: str):
    m = MARK.search(line)
    if not m:
        return None
    text = m.group(1).rstrip()
    if text.startswith("raises"):
        return text
    # the value may itself contain runs of blanks; the human remark starts at the first run of three blanks
    # after which what is left of the value still parses
    for gap in re.finditer(r"\s{3,}", text):
        head = text[: gap.start()]
        try:
            ast.literal_eval(head)
            return head
        except (ValueError, SyntaxError):
            continue
    return text


def check_file(path: Path):
    text = path.read_text(encoding="utf-8")
    namespace: dict = {}
    ok = bad = skipped = 0
    failures = []
    for block in FENCE.findall(text):
        try:
            tree = ast.parse(block)
        except SyntaxError as exc:
            failures.append(f"{path.name}: syntax error in a block: {exc}")
            bad += 1
            continue
        if any(isinstance(n, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef, ast.AnnAssign)) for n in ast.walk(tree)):
            skipped += 1
            continue
        lines = block.splitlines()
        for node in tree.body:
            last = lines[node.end_lineno - 1]
            expected = expected_of(last)
            if expected is None and node.end_lineno < len(lines) and re.match(r"\s*#\s*->", lines[node.end_lineno]):
                expected = expected_of(lines[node.end_lineno])   # the value on the line below a long call
            source = ast.get_source_segment(block, node)
            with warnings.catch_warnings():
                warnings.simplefilter("ignore")
                try:
                    if expected is None:
                        exec(compile(ast.Module([node], []), str(path), "exec"), namespace)
                        continue
                    if expected.startswith("raises"):
                        try:
                            exec(compile(ast.Module([node], []), str(path), "exec"), namespace)
                        except Exception:
                            ok += 1
                        else:
                            bad += 1
                            failures.append(f"{path.name}: should raise, did not:\n    {source}")
                        continue
                    want = ast.literal_eval(expected)
                    if isinstance(node, ast.Expr):
                        got = eval(compile(ast.Expression(node.value), str(path), "eval"), namespace)
                    else:
                        exec(compile(ast.Module([node], []), str(path), "exec"), namespace)
                        got = eval(compile(ast.Expression(node.targets[0]), str(path), "eval"), namespace)
                    if got == want:
                        ok += 1
                    else:
                        bad += 1
                        failures.append(f"{path.name}:\n    {source}\n    expected {want!r}\n    got      {got!r}")
                except Exception as exc:  # a statement that cannot run
                    if expected is None:
                        skipped += 1
                    else:
                        bad += 1
                        failures.append(f"{path.name}: {source}\n    raised {type(exc).__name__}: {exc}")
    return ok, bad, skipped, failures


def main(args):
    files = []
    for arg in args or ["README.md", "docs"]:
        p = Path(arg)
        files += sorted(p.rglob("*.md")) if p.is_dir() else [p]
    total_ok = total_bad = 0
    for f in files:
        ok, bad, skipped, failures = check_file(f)
        total_ok += ok
        total_bad += bad
        print(f"{f}: {ok} ok, {bad} failed, {skipped} skipped")
        for failure in failures:
            print("  FAIL", failure)
    print(f"\n{total_ok} examples agree with the code, {total_bad} do not.")
    return 1 if total_bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
