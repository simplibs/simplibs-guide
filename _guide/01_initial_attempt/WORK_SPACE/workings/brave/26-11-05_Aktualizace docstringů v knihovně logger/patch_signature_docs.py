"""
patch_signature_docs.py

One-off patch script for simplibs-signature: code fixes, docstrings and
_DESIGN_NOTES, applied in place. Put it in the repository root and run:

    python patch_signature_docs.py --dry-run     # report only, writes nothing
    python patch_signature_docs.py               # apply

Options:
    --root PATH   path of the signature package
                  (default: <script dir>/src/simplibs/signature)

The script is idempotent: a second run finds every change already applied
and writes nothing. It stops with a clear message when a piece of code it
expects to change is neither in the old nor in the new form.
"""

import argparse
import ast
import io
import re
import shutil
import sys
import tokenize
from pathlib import Path


# =============================================================================
# Engine
# =============================================================================

class PatchError(Exception):
    """A patch step could not be applied."""


class Patcher:
    """Applies file operations under one package root and reports them."""

    def __init__(self, root: Path, dry_run: bool) -> None:
        self.root = root
        self.dry_run = dry_run
        self.changed: list[str] = []
        self.unchanged: list[str] = []
        self.aliases: dict[str, str] = {}   # dry run only: new path -> where the file still is

    # --- helpers -------------------------------------------------------------

    def _path(self, rel: str) -> Path:
        # Dry run: a file that has not really been moved yet is looked up where it still is
        for new, old in sorted(self.aliases.items(), key=lambda kv: -len(kv[0])):
            if rel == new or rel.startswith(new + "/"):
                rel = old + rel[len(new):]
                break
        return self.root / rel

    def _read(self, rel: str) -> str:
        path = self._path(rel)
        if not path.exists():
            raise PatchError(f"File not found: {rel}")
        return path.read_text(encoding="utf-8")

    def _store(self, rel: str, old: str | None, new: str, what: str) -> None:
        if old == new:
            self.unchanged.append(f"{rel}  ({what})")
            return
        self.changed.append(f"{rel}  ({what})")
        if self.dry_run:
            return
        path = self._path(rel)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(new, encoding="utf-8", newline="\n")

    # --- operations ----------------------------------------------------------

    def write(self, rel: str, code: str, notes: str | None = None) -> None:
        """Write a whole file (used for tiny files: constants and inits)."""
        content = code.strip("\n") + "\n"
        if notes is not None:
            content += "\n\n" + notes_block(notes)
        old = self._path(rel).read_text(encoding="utf-8") if self._path(rel).exists() else None
        self._store(rel, old, content, "written")

    def replace(self, rel: str, old: str, new: str) -> None:
        """Replace one exact piece of code. Already-applied changes are skipped."""
        text = self._read(rel)
        if old in text:
            if text.count(old) != 1:
                raise PatchError(f"{rel}: the text to replace is not unique:\n{old}")
            self._store(rel, text, text.replace(old, new), "code")
        elif new in text:
            self.unchanged.append(f"{rel}  (code)")
        else:
            raise PatchError(f"{rel}: expected code not found:\n{old}")

    def set_notes(self, rel: str, notes: str) -> None:
        """Replace the _DESIGN_NOTES block of a file, or append one."""
        text = self._read(rel)
        block = notes_block(notes)
        pattern = re.compile(r'_DESIGN_NOTES\s*=\s*"""(?:.|\n)*?"""\n?', re.MULTILINE)
        if pattern.search(text):
            new = pattern.sub(lambda _m: block, text, count=1)
        else:
            new = text.rstrip("\n") + "\n\n\n" + block
        self._store(rel, text, new, "notes")

    def set_docstring(self, rel: str, qualname: str, doc: str) -> None:
        """Replace (or insert) the docstring of a function, class or method."""
        text = self._read(rel)
        new = with_docstring(text, qualname, doc, rel)
        self._store(rel, text, new, f"docstring {qualname}")

    def move(self, src: str, dst: str) -> None:
        """Move a file or folder; skipped when already moved."""
        s, d = self._path(src), self._path(dst)
        if d.exists() and not s.exists():
            self.unchanged.append(f"{src} -> {dst}  (moved)")
            return
        if not s.exists():
            raise PatchError(f"Cannot move, source not found: {src}")
        if d.exists():
            raise PatchError(f"Cannot move, destination already exists: {dst}")
        self.changed.append(f"{src} -> {dst}  (moved)")
        if self.dry_run:
            self.aliases[dst] = src
        else:
            d.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(str(s), str(d))

    def exists(self, rel: str) -> bool:
        return self._path(rel).exists()


def notes_block(notes: str) -> str:
    """Format a _DESIGN_NOTES assignment."""
    return '_DESIGN_NOTES = """\n' + notes.strip("\n") + '\n"""\n'


def _find_node(tree: ast.AST, qualname: str, rel: str) -> ast.AST:
    node: ast.AST = tree
    for part in qualname.split("."):
        for child in getattr(node, "body", []):
            if isinstance(child, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)) and child.name == part:
                node = child
                break
        else:
            raise PatchError(f"{rel}: '{qualname}' not found")
    return node


def _header_end_line(text: str, node: ast.AST) -> int:
    """1-based line of the colon that closes a def/class header."""
    depth = 0
    for tok in tokenize.generate_tokens(io.StringIO(text).readline):
        if tok.start[0] < node.lineno:
            continue
        if tok.type == tokenize.OP:
            if tok.string in "([{":
                depth += 1
            elif tok.string in ")]}":
                depth -= 1
            elif tok.string == ":" and depth == 0:
                return tok.end[0]
    raise PatchError("Could not find the end of a header")


def render_docstring(doc: str, indent: str) -> list[str]:
    """Lines of a docstring: summary next to the quotes, closing quotes alone."""
    lines = doc.strip("\n").split("\n")
    if len(lines) == 1:
        return [f'{indent}"""{lines[0]}"""']
    out = [f'{indent}"""{lines[0]}']
    out += [f"{indent}{line}" if line.strip() else "" for line in lines[1:]]
    out.append(f'{indent}"""')
    return out


def with_docstring(text: str, qualname: str, doc: str, rel: str) -> str:
    tree = ast.parse(text)
    node = _find_node(tree, qualname, rel)
    lines = text.split("\n")
    indent = " " * (node.col_offset + 4)
    block = render_docstring(doc, indent)
    first = node.body[0]
    has_doc = (
        isinstance(first, ast.Expr)
        and isinstance(first.value, ast.Constant)
        and isinstance(first.value.value, str)
    )
    if has_doc:
        lines[first.lineno - 1:first.end_lineno] = block
    else:
        at = _header_end_line(text, node)
        following = lines[at] if at < len(lines) else ""
        insert = block + ([""] if following.strip() else [])
        lines[at:at] = insert
    return "\n".join(lines)


# =============================================================================
# Shared documentation fragments (one wording for every public signature)
# =============================================================================

D_VALIDATE = (
    "_validate_call: Reserved switch of `@validate_call`. False skips the\n"
    "    validation of the arguments; trusted internal callers pass it."
)
D_ACCEPT = (
    "accept_double: If False, a name collision raises `ParamError`. If True,\n"
    "    `replace_double` decides who wins."
)
D_REPLACE = (
    "replace_double: True: the later parameter replaces the earlier one.\n"
    "    False: the earlier one stays. In flat mode the later one is kept as\n"
    "    well, renamed to `name_1`, `name_2`, ..."
)
D_VARIADIC = (
    "include_variadic: If False, every `*args` and `**kwargs` is left out,\n"
    "    whatever it is called."
)
D_BINDING = "include_binding: If False, parameters named `self` and `cls` are left out."
D_FLAT = (
    "flat_to_kwargs: If True, every parameter becomes keyword-only; `*args`\n"
    "    is dropped and all `**kwargs` merge into one."
)


def args(*items: str) -> str:
    """Build an Args section: the first line of an item at 4 spaces, the rest deeper."""
    out = ["Args:"]
    for item in items:
        lines = item.split("\n")
        out.append("    " + lines[0])
        out += ["    " + line for line in lines[1:]]
    return "\n".join(out)


WHERE_ERROR_POINTS = (
    "Every error raised here is a `ParamError` from `simplibs-exception`, which\n"
    "leaves all simplibs frames out of the reported location, so the message points\n"
    "to the caller's code. See the notes of the package root."
)


# =============================================================================
# Step 1 — collector/_constants
# =============================================================================

def step_collector_constants(p: Patcher) -> None:
    base = "collector/_constants"

    # --- kinds ---------------------------------------------------------------
    kinds = {
        "EMPTY": (
            "import inspect\nfrom typing import Final\n\n\nEMPTY: Final = inspect.Parameter.empty\n"
            '"""Marker of a missing default value or annotation (`inspect.Parameter.empty`)."""',
            "# EMPTY — The Marker of \"Nothing Given\"\n\n"
            "## Purpose\n"
            "`inspect.Parameter.empty` is how the standard library says \"this parameter has no\n"
            "default\" and \"this parameter has no annotation\". The collector asks that\n"
            "question for every parameter it stores (`param.default is EMPTY`).\n\n"
            "## Why an Alias\n"
            "One short name, imported from one place, instead of a four-part attribute path\n"
            "repeated in every method. It is the same object, so `is` comparison works\n"
            "with values that come from `inspect` itself.",
        ),
        "KEYWORD_ONLY": (
            "import inspect\nfrom typing import Final\n\n\nKEYWORD_ONLY: Final[inspect._ParameterKind] = inspect.Parameter.KEYWORD_ONLY\n"
            '"""The kind of a parameter that can only be passed by name (after `*` or `*args`)."""',
            "# KEYWORD_ONLY — Parameters Passed by Name Only\n\n"
            "## Purpose\n"
            "One of the five kinds the collector stores. It is also the single target kind\n"
            "of flat mode, where every regular parameter is turned into this one.\n\n"
            "## Why an Alias\n"
            "Short, grep-able and imported from one place, instead of `inspect.Parameter.KEYWORD_ONLY`\n"
            "spelled out in every method.",
        ),
        "POSITIONAL_ONLY": (
            "import inspect\nfrom typing import Final\n\n\nPOSITIONAL_ONLY: Final[inspect._ParameterKind] = inspect.Parameter.POSITIONAL_ONLY\n"
            '"""The kind of a parameter that can only be passed by position (before `/`)."""',
            "# POSITIONAL_ONLY — Parameters Passed by Position Only\n\n"
            "## Purpose\n"
            "The first of the five kinds, in the order Python requires. The collector also\n"
            "uses it to judge the order of defaults: once an optional positional-only\n"
            "parameter is stored, a required one can no longer follow.\n\n"
            "## Why an Alias\n"
            "Short, grep-able and imported from one place.",
        ),
        "POSITIONAL_OR_KEYWORD": (
            "import inspect\nfrom typing import Final\n\n\nPOSITIONAL_OR_KEYWORD: Final[inspect._ParameterKind] = inspect.Parameter.POSITIONAL_OR_KEYWORD\n"
            '"""The kind of an ordinary parameter, passed by position or by name."""',
            "# POSITIONAL_OR_KEYWORD — The Ordinary Parameter\n\n"
            "## Purpose\n"
            "The kind of a plain `def f(x)` parameter, and the second in the order Python\n"
            "requires. A required parameter of this kind may not follow an optional one\n"
            "of this kind or of `POSITIONAL_ONLY`.\n\n"
            "## Why an Alias\n"
            "Short, grep-able and imported from one place.",
        ),
        "VAR_POSITIONAL": (
            "import inspect\nfrom typing import Final\n\n\nVAR_POSITIONAL: Final[inspect._ParameterKind] = inspect.Parameter.VAR_POSITIONAL\n"
            '"""The kind of `*args`, which collects the surplus positional arguments."""',
            "# VAR_POSITIONAL — The `*args` Kind\n\n"
            "## Purpose\n"
            "A signature holds at most one of this kind. The collector treats a second one\n"
            "as a name collision even when it has a different name, and flat mode drops it\n"
            "because a keyword-only API has no place for it.\n\n"
            "## Why an Alias\n"
            "Short, grep-able and imported from one place.",
        ),
        "VAR_KEYWORD": (
            "import inspect\nfrom typing import Final\n\n\nVAR_KEYWORD: Final[inspect._ParameterKind] = inspect.Parameter.VAR_KEYWORD\n"
            '"""The kind of `**kwargs`, which collects the surplus keyword arguments."""',
            "# VAR_KEYWORD — The `**kwargs` Kind\n\n"
            "## Purpose\n"
            "A signature holds at most one of this kind, and it is always last. The\n"
            "collector treats a second one as a name collision even when it has a different\n"
            "name; flat mode merges all of them into the single `KWARGS` placeholder.\n\n"
            "## Why an Alias\n"
            "Short, grep-able and imported from one place.",
        ),
    }
    for name, (code, notes) in kinds.items():
        p.write(f"{base}/kinds/{name}.py", code, notes)

    p.write(
        f"{base}/kinds/__init__.py",
        "from .EMPTY import EMPTY\nfrom .KEYWORD_ONLY import KEYWORD_ONLY\n"
        "from .POSITIONAL_ONLY import POSITIONAL_ONLY\n"
        "from .POSITIONAL_OR_KEYWORD import POSITIONAL_OR_KEYWORD\n"
        "from .VAR_KEYWORD import VAR_KEYWORD\nfrom .VAR_POSITIONAL import VAR_POSITIONAL",
        "# Collector Kind Constants Sub-Package\n\n"
        "## Purpose\n"
        "Short names for the five parameter kinds the collector stores, and for the\n"
        "marker of a missing default. Plain imports, no `__all__`: the package root\n"
        "decides what is public.\n\n"
        "## Internal Components Registry\n\n"
        "| Component               | Type     | Description                                         |\n"
        "| :---------------------- | :------- | :-------------------------------------------------- |\n"
        "| `EMPTY`                 | Constant | `inspect.Parameter.empty`, \"no default / annotation\". |\n"
        "| `KEYWORD_ONLY`          | Constant | Parameters passed by name only.                     |\n"
        "| `POSITIONAL_ONLY`       | Constant | Parameters passed by position only.                 |\n"
        "| `POSITIONAL_OR_KEYWORD` | Constant | Ordinary parameters.                                |\n"
        "| `VAR_KEYWORD`           | Constant | The `**kwargs` kind.                                |\n"
        "| `VAR_POSITIONAL`        | Constant | The `*args` kind.                                   |",
    )

    # --- strings -------------------------------------------------------------
    p.write(
        f"{base}/strings/CONTAIN_DEFAULT.py",
        'from typing import Final\n\n\nCONTAIN_DEFAULT: Final[str] = "default"\n'
        '"""Storage tier of the parameters that have a default value."""',
        "# CONTAIN_DEFAULT — The Tier of Optional Parameters\n\n"
        "## Purpose\n"
        "The key of the second list inside every kind of the collector's storage map.\n"
        "`get_ordered_params` reads it after `WITHOUT_DEFAULT`, which puts required\n"
        "parameters before optional ones inside each kind, as Python demands.\n\n"
        "## Why a String Key\n"
        "The storage map is `kind -> tier -> list`. Named tiers are readable at the\n"
        "call site and cannot be confused with a list index.",
    )
    p.write(
        f"{base}/strings/WITHOUT_DEFAULT.py",
        'from typing import Final\n\n\nWITHOUT_DEFAULT: Final[str] = "no_default"\n'
        '"""Storage tier of the parameters that have no default value."""',
        "# WITHOUT_DEFAULT — The Tier of Required Parameters\n\n"
        "## Purpose\n"
        "The key of the first list inside every kind of the collector's storage map.\n"
        "Variadic parameters (`*args`, `**kwargs`) can never have a default, so they\n"
        "always live here.\n\n"
        "## Why a String Key\n"
        "The storage map is `kind -> tier -> list`. Named tiers are readable at the\n"
        "call site and cannot be confused with a list index.",
    )
    p.write(
        f"{base}/strings/__init__.py",
        "from .CONTAIN_DEFAULT import CONTAIN_DEFAULT\nfrom .WITHOUT_DEFAULT import WITHOUT_DEFAULT",
        "# Collector Tier Constants Sub-Package\n\n"
        "## Purpose\n"
        "The two keys that split every kind of the storage map into required and\n"
        "optional parameters. Plain imports, no `__all__`: the package root decides\n"
        "what is public.\n\n"
        "## Internal Components Registry\n\n"
        "| Component         | Type     | Description                                |\n"
        "| :---------------- | :------- | :----------------------------------------- |\n"
        "| `CONTAIN_DEFAULT` | Constant | Tier of parameters with a default value.   |\n"
        "| `WITHOUT_DEFAULT` | Constant | Tier of parameters without a default value.|",
    )

    # --- groups --------------------------------------------------------------
    p.write(
        f"{base}/groups/BINDING_NAMES.py",
        'from typing import Final\n\n\nBINDING_NAMES: Final[frozenset[str]] = frozenset({"cls", "self"})\n'
        '"""The conventional names of the bound first parameter of a method."""',
        "# BINDING_NAMES — The Parameters a Method Gets for Free\n\n"
        "## Purpose\n"
        "`self` and `cls` are filled in by Python when a method is called, so a signature\n"
        "built for the caller usually should not show them. The collector adds these names\n"
        "to its exclusions when `include_binding=False`.\n\n"
        "## Why Names, Not a Kind\n"
        "A bound parameter is an ordinary `POSITIONAL_OR_KEYWORD` one; nothing but the\n"
        "convention marks it. Variadics, by contrast, have a kind of their own and are\n"
        "filtered by it (see `add_param`).\n\n"
        "## Why a `frozenset`\n"
        "Immutable, so no caller can change what every other caller excludes, and it\n"
        "feeds `set.update` directly.",
    )
    p.write(
        f"{base}/groups/__init__.py",
        "from .BINDING_NAMES import BINDING_NAMES",
        "# Collector Group Constants Sub-Package\n\n"
        "## Purpose\n"
        "Sets of names the collector can exclude as a group. Plain imports, no\n"
        "`__all__`: the package root decides what is public.\n\n"
        "## Internal Components Registry\n\n"
        "| Component       | Type     | Description                                  |\n"
        "| :-------------- | :------- | :------------------------------------------- |\n"
        "| `BINDING_NAMES` | Constant | `self` and `cls`, as an immutable set.       |",
    )
    # VARIADIC_NAMES is gone: variadics are now excluded by kind.
    if p.exists(f"{base}/groups/VARIADIC_NAMES.py"):
        p.changed.append(f"{base}/groups/VARIADIC_NAMES.py  (deleted: variadics are excluded by kind)")
        if not p.dry_run:
            p._path(f"{base}/groups/VARIADIC_NAMES.py").unlink()

    p.write(
        f"{base}/__init__.py",
        "from .groups import BINDING_NAMES\n"
        "from .kinds import (\n    EMPTY,\n    KEYWORD_ONLY,\n    POSITIONAL_ONLY,\n"
        "    POSITIONAL_OR_KEYWORD,\n    VAR_KEYWORD,\n    VAR_POSITIONAL,\n)\n"
        "from .strings import (\n    CONTAIN_DEFAULT,\n    WITHOUT_DEFAULT,\n)",
        "# Collector Constants Sub-Package\n\n"
        "## Purpose\n"
        "The fixed vocabulary of the collector: parameter kinds, storage tiers and the\n"
        "names of bound parameters. Plain imports, no `__all__`: the package root\n"
        "decides what is public.\n\n"
        "## Internal Components Registry\n\n"
        "| Component | Type        | Description                                              |\n"
        "| :-------- | :---------- | :------------------------------------------------------- |\n"
        "| `groups`  | Sub-package | `BINDING_NAMES`, the names excluded as a group.          |\n"
        "| `kinds`   | Sub-package | The five parameter kinds and the `EMPTY` marker.         |\n"
        "| `strings` | Sub-package | The two storage tiers, with and without a default.       |",
    )


# =============================================================================
# Step 2 — collector/_methods and collector/ParameterCollector
# =============================================================================

def step_collector_methods(p: Patcher) -> None:
    base = "collector/_methods"

    # --- validations ---------------------------------------------------------
    p.write(
        f"{base}/validations/raise_duplicate_parameter_error.py",
        '''
import inspect
from typing import NoReturn
from simplibs.exception import ParamError


def raise_duplicate_parameter_error(
    param: inspect.Parameter,
    existing_name: str | None = None,
) -> NoReturn:
    """Raise the error for a parameter that collides with one already stored.

    Args:
        param: The parameter that was being added.
        existing_name: The name of the stored parameter it collides with.
            `None`, or the same name, for an ordinary name collision. A
            different name means a second `*args` or `**kwargs`.

    Raises:
        ParamError: Always (also catchable as `ValueError`).
    """

    # 1. Same name, or a second variadic of a kind that is already stored
    if existing_name is None or existing_name == param.name:
        problem = f"Parameter '{param.name}' is already defined in this signature."
    else:
        problem = (
            f"Parameter '{param.name}' collides with the already defined "
            f"{param.kind.description} parameter '{existing_name}'; "
            "a signature can have only one of each."
        )

    # 2. Raise
    raise ParamError(
        error_name = "DUPLICATE PARAMETER ERROR",
        label = "param.name",
        value = param.name,
        expected  = "a unique parameter name",
        problem = problem,
        how_to_fix = (
            f"Ensure that the parameter name '{param.name}' is unique within the signature.",
            "If you intend to overwrite existing parameters, set 'accept_double=True' in the collector.",
            "Check if you are accidentally adding the same source or function multiple times.",
        ),
        exception = ValueError,
    )
''',
        """
# raise_duplicate_parameter_error — A Name Is Taken

## Purpose
The one place the message for a collision is written. Raised by `add_param` and
by flat mode when `accept_double=False`.

## Two Kinds of Collision
The same name twice is the obvious one. A second `*args` (or `**kwargs`) under
another name is the other: `inspect` accepts `(*a, *b)` without complaint, so
the collector refuses it first. `existing_name` tells the two apart and the
message names the stored parameter.

## Also a `ValueError`
`exception=ValueError` puts it into the MRO, so `except ValueError` still works.
""",
    )

    p.write(
        f"{base}/validations/raise_invalid_parameter_order_error.py",
        '''
from typing import NoReturn
import inspect
from simplibs.exception import ParamError


def raise_invalid_parameter_order_error(
    param: inspect.Parameter
) -> NoReturn:
    """Raise the error for a required positional parameter after an optional one.

    Args:
        param: The required parameter that was being added.

    Raises:
        ParamError: Always (also catchable as `SyntaxError`).
    """

    raise ParamError(
        error_name = "INVALID PARAMETER ORDER",
        label = "param.name",
        value = param.name,
        expected = "non-default parameters before default parameters",
        problem = (
            f"Parameter '{param.name}' (no default value) cannot follow "
            "parameters that already have default values."
        ),
        how_to_fix = (
            "Ensure all mandatory parameters (without defaults) are added "
            "before optional parameters (with defaults).",
            "Check the order of your sources or extra_params.",
        ),
        exception = SyntaxError,
    )
''',
        """
# raise_invalid_parameter_order_error — Required After Optional

## Purpose
Raised by `_positional_empty_order_check`: Python does not allow
`def f(a=1, b)`.

## Also a `SyntaxError`
`exception=SyntaxError` puts it into the MRO. It is the error Python itself
raises for this shape, so callers who already catch it keep working.

## Label
`param.name`, the same label as the duplicate error, so the two read alike.
""",
    )

    p.set_docstring(
        f"{base}/validations/raise_invalid_parameter_kind_error.py",
        "raise_invalid_parameter_kind_error",
        "Raise the error for a parameter whose kind the collector cannot store.\n\n"
        + args(
            "param: The parameter that was being added.",
            "e: The `KeyError` raised by the storage lookup.",
        )
        + "\n\nRaises:\n    ParamError: Always, with `e` as the intercepted exception.",
    )
    p.set_notes(
        f"{base}/validations/raise_invalid_parameter_kind_error.py",
        """
# raise_invalid_parameter_kind_error — A Kind Nobody Expected

## Purpose
`inspect` knows five kinds and the storage map has a slot for each. This is the
answer when a parameter brings a sixth, for example an object that only pretends
to be an `inspect.Parameter`. Raised by `add_param`.

## Intercepting the `KeyError`
`exception=e` hands over the original error, so it stays visible and
`except KeyError` still catches it.
""",
    )

    p.write(
        f"{base}/validations/__init__.py",
        "from .raise_duplicate_parameter_error import raise_duplicate_parameter_error\n"
        "from .raise_invalid_parameter_kind_error import raise_invalid_parameter_kind_error\n"
        "from .raise_invalid_parameter_order_error import raise_invalid_parameter_order_error",
        """
# Collector Validations Sub-Package

## Purpose
The errors of the collector, one function per message. Plain imports, no
`__all__`: the package root decides what is public.

## Internal Components Registry

| Component                            | Type     | Description                                        |
| :----------------------------------- | :------- | :------------------------------------------------- |
| `raise_duplicate_parameter_error`    | Function | A name, or a second variadic, is already stored.   |
| `raise_invalid_parameter_kind_error` | Function | A kind the storage map has no slot for.            |
| `raise_invalid_parameter_order_error`| Function | A required positional parameter after an optional. |
""",
    )

    # --- _remove_param -------------------------------------------------------
    p.write(
        f"{base}/_remove_param.py",
        '''
import inspect


def _remove_param(
    name: str,
    seen_names: dict[str, tuple[inspect._ParameterKind, str]],
    params_map: dict[inspect._ParameterKind, dict[str, list[inspect.Parameter]]]
) -> None:
    """Remove a stored parameter, and forget its name.

    Args:
        name: The name of the stored parameter. An unknown name does nothing.
        seen_names: The name index of the collector (changed in place).
        params_map: The tiered storage of the collector (changed in place).
    """

    # 1. Unknown name, nothing to remove
    if name not in seen_names:
        return

    # 2. Forget the name, and take the parameter out of its tier
    kind_key, default_key = seen_names.pop(name)
    params_map[kind_key][default_key] = [
        p for p in params_map[kind_key][default_key]
        if p.name != name
    ]
''',
        """
# _remove_param — Take One Out of the Storage

## Purpose
The only place a stored parameter is removed. Used when a later parameter
replaces an earlier one.

## Why It Forgets the Name
The name index and the storage have to say the same thing. When a second
`*b` replaces a stored `*a`, the name `a` must stop being "seen", or a later
real parameter `a` would be taken for a duplicate. The index tells which tier
to look in, so removal never scans the whole map.
""",
    )

    # --- _find_colliding_name (new) ------------------------------------------
    p.write(
        f"{base}/_find_colliding_name.py",
        '''
import inspect
# Outers
from .._constants.strings import WITHOUT_DEFAULT
from .._constants.kinds import VAR_POSITIONAL, VAR_KEYWORD


def _find_colliding_name(
    param: inspect.Parameter,
    seen_names: dict[str, tuple[inspect._ParameterKind, str]],
    params_map: dict[inspect._ParameterKind, dict[str, list[inspect.Parameter]]]
) -> str | None:
    """Find the stored parameter that a new parameter collides with.

    Args:
        param: The parameter that is about to be stored.
        seen_names: The name index of the collector.
        params_map: The tiered storage of the collector.

    Returns:
        The name of the stored parameter, or `None` if there is no collision.
        A collision is the same name, or a second `*args` / `**kwargs` under
        any other name.
    """

    # 1. The same name is always a collision
    if param.name in seen_names:
        return param.name

    # 2. A signature holds one variadic of each kind, whatever it is called
    if param.kind in (VAR_POSITIONAL, VAR_KEYWORD):
        stored = params_map[param.kind][WITHOUT_DEFAULT]
        if stored:
            return stored[0].name

    # 3. Nothing in the way
    return None
''',
        """
# _find_colliding_name — Who Is Already Sitting There

## Purpose
`add_param` has one rule for "this parameter meets one that is already stored":
accept or refuse, keep or replace. This function decides *whether* they meet.

## Variadics Are One Slot Per Kind
`inspect.Signature` accepts `(*a, *b)` even with validation on, so nothing
downstream would catch it. Treating `*args` as one slot (and `**kwargs` as one)
gives the existing policy a meaning for them: refuse, keep the first, or let the
later one replace the earlier. Flat mode already behaves this way for `**kwargs`.

## Why the Stored Name Is Returned
The caller removes the stored parameter by name, and for a variadic that name
is not the name of the new parameter.
""",
    )

    # --- add_param -----------------------------------------------------------
    p.write(
        f"{base}/add_param.py",
        '''
import inspect
# Outers
from .._constants.strings import WITHOUT_DEFAULT, CONTAIN_DEFAULT
from .._constants.kinds import EMPTY, VAR_POSITIONAL, VAR_KEYWORD
# Inners
from ._positional_empty_order_check import _positional_empty_order_check
from ._find_colliding_name import _find_colliding_name
from ._flat_params_to_kwargs import _flat_params_to_kwargs
from ._remove_param import _remove_param
from .validations import (
    raise_duplicate_parameter_error,
    raise_invalid_parameter_kind_error,
)


def add_param(
    param: inspect.Parameter,
    excluded_names: set[str],
    include_variadic: bool,
    flat_to_kwargs: bool,
    accept_double: bool,
    replace_double: bool,
    seen_names: dict[str, tuple[inspect._ParameterKind, str]],
    params_map: dict[inspect._ParameterKind, dict[str, list[inspect.Parameter]]]
) -> None:
    """Store one parameter, subject to the exclusion, collision and order rules.

    ARGS_PLACEHOLDER

    Raises:
        ParamError: On a refused collision, a required positional parameter
            after an optional one, or a kind that cannot be stored.
    """

    # 1. Exclusion by name (the caller's names, `self` and `cls`)
    if param.name in excluded_names:
        return

    # 2. Exclusion by kind: a variadic is recognised by what it is, not by its name
    if not include_variadic and param.kind in (VAR_POSITIONAL, VAR_KEYWORD):
        return

    # 3. Flat mode has its own storage rules
    if flat_to_kwargs:
        _flat_params_to_kwargs(
            param=param,
            params_map=params_map,
            seen_names=seen_names,
            accept_double=accept_double,
            replace_double=replace_double
        )
        return

    # 4. Collision: the same name, or a second variadic of a kind already stored
    colliding_name = _find_colliding_name(param, seen_names, params_map)
    if colliding_name is not None:

        # 4.1 Strict: a collision is an error
        if not accept_double:
            raise_duplicate_parameter_error(param, colliding_name)

        # 4.2 The original stays, the new parameter is dropped
        if not replace_double:
            return

        # 4.3 The new parameter replaces the stored one
        _remove_param(colliding_name, seen_names, params_map)

    # 5. A required positional parameter may not follow an optional one
    _positional_empty_order_check(param, params_map)

    # 6. Pick the tier: with or without a default
    inner_key = WITHOUT_DEFAULT if param.default is EMPTY else CONTAIN_DEFAULT

    # 7. Store it
    try:
        params_map[param.kind][inner_key].append(param)

    # 8. A kind the storage map does not know
    except KeyError as e:
        raise_invalid_parameter_kind_error(param, e)

    # 9. Index the name
    seen_names[param.name] = (param.kind, inner_key)
'''.replace("    ARGS_PLACEHOLDER\n", "    " + args(
            "param: The parameter to store.",
            "excluded_names: Names to leave out.",
            "include_variadic: If False, `*args` and `**kwargs` are left out by kind.",
            "flat_to_kwargs: Flat mode: store everything as keyword-only.",
            "accept_double: If False, a collision raises.",
            "replace_double: True: the new parameter replaces the stored one.\n"
            "    False: the stored one stays.",
            "seen_names: The name index (changed in place).",
            "params_map: The tiered storage (changed in place).",
        ).replace("\n", "\n    ") + "\n"),
        """
# add_param — The Single Entry Door of the Collector

## Purpose
Every parameter that reaches the collector goes through this function, and it
decides in a fixed order what happens to it. `ParameterCollector.add_param` only
passes its state in.

## The Order
1. Names the caller excluded, `self` and `cls` are dropped.
2. Variadics are dropped if `include_variadic=False`.
3. Flat mode takes over.
4. A collision is refused, resolved in favour of the old or the new.
5. A required positional parameter after an optional one is refused.
6. The parameter is stored in its kind and tier, and its name is indexed.

## Variadics by Kind
Names do not identify a variadic: `*a` and `**options` are as variadic as
`*args`. `include_variadic=False` therefore looks at the kind. `self` and `cls`
have no kind of their own, so they stay a matter of names (`BINDING_NAMES`).

## Why Exclusion Comes First
An excluded parameter must leave no trace: no collision, no order check, no
renaming in flat mode.

## Where an Error Points
Every error here is a `ParamError`; see the notes of the package root.
""",
    )

    # --- _flat_params_to_kwargs ----------------------------------------------
    p.set_docstring(
        f"{base}/_flat_params_to_kwargs.py",
        "_flat_params_to_kwargs",
        "Store a parameter for flat mode: everything keyword-only.\n\n"
        + args(
            "param: The parameter to store.",
            "params_map: The tiered storage (changed in place).",
            "seen_names: The name index (changed in place).",
            "accept_double: If False, a name collision raises.",
            "replace_double: True: the new parameter replaces the stored one.\n"
            "    False: both are kept, the new one renamed to `name_1`, `name_2`, ...",
        )
        + "\n\nRaises:\n    ParamError: On a name collision when `accept_double` is False.",
    )
    p.set_notes(
        f"{base}/_flat_params_to_kwargs.py",
        """
# _flat_params_to_kwargs — Many Signatures, One Keyword-Only API

## Purpose
Merging unrelated signatures usually ends in clashes of kinds and defaults.
Flat mode removes the problem: every regular parameter becomes `KEYWORD_ONLY`.
Keyword-only parameters may follow each other in any order, with or without
defaults, so nothing can be in the wrong place.

## What Happens to Each Kind
| Kind                     | Result                                                |
| :----------------------- | :---------------------------------------------------- |
| `VAR_POSITIONAL`         | Dropped: a keyword-only API has no place for it.      |
| `VAR_KEYWORD`            | All merge into one `KWARGS` placeholder.              |
| Everything else          | Stored as `KEYWORD_ONLY`.                             |

## Smart Renaming
With `replace_double=False` the normal mode drops the later duplicate. Flat mode
exists to merge without losing anything, so it keeps both and renames the later
one to `name_1`, `name_2`, ... until the name is free. This difference is
intended and is documented on `replace_double` in every public function.

## One Tier
Every parameter goes into `CONTAIN_DEFAULT`, even one without a default. Keeping
a single list preserves the order in which the parameters arrived; the order
inside keyword-only parameters does not matter to Python.

## `**kwargs` Ignores `accept_double`
Two `**kwargs` are not a clash worth an error here: they are folded into one.
""",
    )

    # --- _positional_empty_order_check ---------------------------------------
    p.set_docstring(
        f"{base}/_positional_empty_order_check.py",
        "_positional_empty_order_check",
        "Refuse a required positional parameter that would follow an optional one.\n\n"
        + args(
            "param: The parameter that is about to be stored.",
            "params_map: The tiered storage, read only.",
        )
        + "\n\nRaises:\n    ParamError: If `param` has no default and a stored parameter of an\n"
        "        earlier or the same positional kind has one.",
    )
    p.set_notes(
        f"{base}/_positional_empty_order_check.py",
        """
# _positional_empty_order_check — The One Order Rule the Storage Cannot Keep

## Purpose
The tiers sort most of it: kinds come in the right order and, inside a kind,
required before optional. Only the two positional kinds cannot be sorted by
the storage. Python forbids `def f(a=1, b)`, and silently reordering would
change the meaning of a call, so the collector refuses instead.

## What Is Checked
| New parameter           | Refused if a stored parameter with a default is in      |
| :---------------------- | :------------------------------------------------------ |
| `POSITIONAL_ONLY`       | `POSITIONAL_ONLY`                                       |
| `POSITIONAL_OR_KEYWORD` | `POSITIONAL_ONLY` or `POSITIONAL_OR_KEYWORD`            |

A parameter with a default is always fine, and keyword-only parameters have no
such rule.

## Called After the Replacement
A replaced parameter has already been removed when the check runs, so it is
never judged against its own predecessor.
""",
    )

    # --- _methods/__init__ ---------------------------------------------------
    p.write(
        f"{base}/__init__.py",
        "from .add_param import add_param",
        """
# Collector Methods Sub-Package

## Purpose
The logic of `ParameterCollector` as plain functions: state goes in as
arguments, so each function can be tested without building a collector. Plain
imports, no `__all__`: the package root decides what is public.

## Internal Components Registry

| Component                       | Type        | Description                                            |
| :------------------------------ | :---------- | :----------------------------------------------------- |
| `add_param`                     | Function    | The single entry door: exclude, collide, order, store. |
| `_find_colliding_name`          | Function    | Which stored parameter a new one collides with.        |
| `_flat_params_to_kwargs`        | Function    | Flat mode: everything keyword-only.                    |
| `_positional_empty_order_check` | Function    | Required positional after optional is refused.         |
| `_remove_param`                 | Function    | Removes a stored parameter and forgets its name.       |
| `validations`                   | Sub-package | The errors of the collector.                           |

Only `add_param` is exported; the underscored functions are its private parts.
""",
    )


def step_collector_class(p: Patcher) -> None:
    rel = "collector/ParameterCollector.py"

    # --- code ----------------------------------------------------------------
    p.replace(rel, "from ._constants.groups import BINDING_NAMES, VARIADIC_NAMES",
              "from ._constants.groups import BINDING_NAMES")
    p.replace(rel, "    _replace_double: bool\n    _flat_to_kwargs: bool\n",
              "    _replace_double: bool\n    _include_variadic: bool\n    _flat_to_kwargs: bool\n")
    p.replace(
        rel,
        "        # 1. Build excluded names set\n"
        "        self._excluded_names = set(excluded_names)\n"
        "        if not include_variadic:\n"
        "            self._excluded_names.update(VARIADIC_NAMES)\n"
        "        if not include_binding:\n"
        "            self._excluded_names.update(BINDING_NAMES)\n\n"
        "        # 2. Store configuration\n"
        "        self._accept_double = accept_double\n",
        "        # 1. Build excluded names set (variadics are excluded by kind, not by name)\n"
        "        self._excluded_names = set(excluded_names)\n"
        "        if not include_binding:\n"
        "            self._excluded_names.update(BINDING_NAMES)\n\n"
        "        # 2. Store configuration\n"
        "        self._include_variadic = include_variadic\n"
        "        self._accept_double = accept_double\n",
    )
    p.replace(rel, "            excluded_names=self._excluded_names,\n            flat_to_kwargs=self._flat_to_kwargs,\n",
              "            excluded_names=self._excluded_names,\n            include_variadic=self._include_variadic,\n"
              "            flat_to_kwargs=self._flat_to_kwargs,\n")

    # --- docstrings ----------------------------------------------------------
    p.set_docstring(
        rel, "ParameterCollector",
        "Collect parameters from any number of sources into one valid, ordered set.\n\n"
        "It applies the exclusion rules, settles name collisions, keeps the order that\n"
        "Python requires and, in flat mode, turns everything into one keyword-only API.\n"
        "Feed it with `add_param` / `add_params`, read the result with\n"
        "`get_ordered_params`.",
    )
    p.set_docstring(
        rel, "ParameterCollector.__init__",
        "Create a collector with its exclusion, collision and mode rules.\n\n"
        + args(
            "excluded_names: Names to leave out (list, set, tuple or generator).",
            D_ACCEPT,
            D_REPLACE,
            D_VARIADIC,
            D_BINDING,
            D_FLAT,
            D_VALIDATE,
        ),
    )
    p.set_docstring(
        rel, "ParameterCollector.add_param",
        "Add one parameter, subject to the exclusion, collision and order rules.\n\n"
        + args("param: The parameter to add.", D_VALIDATE)
        + "\n\nRaises:\n    ParamError: On a refused collision (`accept_double=False`), a required\n"
        "        positional parameter after an optional one, or an unsupported kind.",
    )
    p.set_docstring(
        rel, "ParameterCollector.add_params",
        "Add several parameters, one after another.\n\n"
        + args("params: The parameters to add, in the order they are given.", D_VALIDATE)
        + "\n\nRaises:\n    ParamError: As `add_param`.",
    )
    p.set_docstring(
        rel, "ParameterCollector.get_ordered_params",
        "Return the stored parameters in the order Python requires.\n\n"
        "Returns:\n"
        "    A tuple ordered by kind (positional-only, ordinary, `*args`, keyword-only,\n"
        "    `**kwargs`) and, inside each kind, required before optional.",
    )

    # --- notes ---------------------------------------------------------------
    p.set_notes(
        rel,
        """
# ParameterCollector — One Valid Parameter Set From Many Sources

## Purpose
Every operation that builds a signature (`create_signature`, `copy_signature`,
`add_params_to_signature`, `delete_params_from_signature`) has the same chore:
take parameters from several places, drop some, settle name collisions and end
with an order Python accepts. The collector is that chore, in one place.

## State

| Attribute           | Role                                                              |
| :------------------ | :---------------------------------------------------------------- |
| `_excluded_names`   | Names to skip: the caller's, plus `self` and `cls` if asked.      |
| `_include_variadic` | If False, every `*args` / `**kwargs` is skipped, by kind.         |
| `_accept_double`    | If False, a collision is an error.                                |
| `_replace_double`   | Who wins a collision: the later or the earlier parameter.         |
| `_flat_to_kwargs`   | Flat mode: everything keyword-only.                               |
| `_seen_names`       | Name -> (kind, tier). Collision lookup and removal in O(1).       |
| `_params_map`       | Kind -> tier -> list. The storage.                                |

## Tiered Storage
Each kind has two lists, `WITHOUT_DEFAULT` and `CONTAIN_DEFAULT`, and
`get_ordered_params` reads them in the order Python requires: positional-only,
ordinary, `*args`, keyword-only, `**kwargs`; required before optional inside a
kind. Because the order comes from the storage, sources can be loaded in any
order.

## Behaviour Lives in Plain Functions
`add_param` (and its private parts) is a function in `_methods`; the class only
holds the state and passes it in. The rules can then be tested without
building a collector.

## What It Refuses
A collision when `accept_double=False`, a required positional parameter after an
optional one, and a kind the storage has no slot for. It does not look at
annotations or default values.

## `include_variadic` and `include_binding`
Different mechanisms on purpose. Variadics have a kind of their own and are
excluded by it, so `*a` and `**options` go as well as `*args`. `self` and `cls`
are ordinary parameters recognised only by convention, so they are excluded by
name.

## Where an Error Points
Every error here is a `ParamError`; see the notes of the package root.
""",
    )

    # --- collector/__init__ --------------------------------------------------
    p.write(
        "collector/__init__.py",
        "from .ParameterCollector import ParameterCollector",
        """
# Parameter Collector Sub-Package

## Purpose
Collects parameters from several sources into one valid, ordered set. Every
signature-building operation of the library stands on it. Plain imports, no
`__all__`: the package root decides what is public.

## Internal Components Registry

| Component            | Type        | Description                                              |
| :------------------- | :---------- | :------------------------------------------------------- |
| `ParameterCollector` | Class       | State and public methods of the collector.               |
| `_constants`         | Sub-package | Parameter kinds, storage tiers and bound-parameter names.|
| `_methods`           | Sub-package | The collector's rules as plain functions.                |
""",
    )


# =============================================================================
# Step 3 — constants/ (ARGS, KWARGS)
# =============================================================================

def step_constants(p: Patcher) -> None:
    p.write(
        "constants/ARGS.py",
        '''
import inspect
from typing import Final


ARGS: Final[inspect.Parameter] = inspect.Parameter(
    name="args",
    kind=inspect.Parameter.VAR_POSITIONAL,
    default=inspect.Parameter.empty,
    annotation=inspect.Parameter.empty,
)
"""A ready-made `*args` parameter."""
''',
        """
# ARGS — A Ready-Made `*args`

## Purpose
Building `inspect.Parameter(name="args", kind=VAR_POSITIONAL, ...)` by hand takes
four arguments for a thing that is always the same. `ARGS` is that parameter,
to be passed as a source to `create_signature`, `signature` or
`ParameterCollector.add_param`.

## Public, Not Used Internally
The library itself never needs it: flat mode drops `*args` instead of creating
one. It is exported as the counterpart of `KWARGS`, for callers who want an
open-ended signature.

## Immutable
`inspect.Parameter` is immutable, so one shared instance is safe.
""",
    )
    p.write(
        "constants/KWARGS.py",
        '''
import inspect
from typing import Final


KWARGS: Final[inspect.Parameter] = inspect.Parameter(
    name="kwargs",
    kind=inspect.Parameter.VAR_KEYWORD,
    default=inspect.Parameter.empty,
    annotation=inspect.Parameter.empty,
)
"""A ready-made `**kwargs` parameter."""
''',
        """
# KWARGS — A Ready-Made `**kwargs`

## Purpose
Building `inspect.Parameter(name="kwargs", kind=VAR_KEYWORD, ...)` by hand takes
four arguments for a thing that is always the same. `KWARGS` is that parameter,
to be passed as a source to `create_signature`, `signature` or
`ParameterCollector.add_param`.

## Used by Flat Mode
Flat mode merges every `**kwargs` it meets, under whatever name, into this one
parameter, so a flattened signature always ends in a plain `**kwargs`.

## Immutable
`inspect.Parameter` is immutable, so one shared instance is safe.
""",
    )
    p.write(
        "constants/__init__.py",
        "from .ARGS import ARGS\nfrom .KWARGS import KWARGS",
        """
# Signature Constants Sub-Package

## Purpose
The two ready-made variadic parameters. Plain imports, no `__all__`: the
package root decides what is public.

## Internal Components Registry

| Component | Type     | Description                                           |
| :-------- | :------- | :---------------------------------------------------- |
| `ARGS`    | Constant | A ready-made `*args` parameter.                       |
| `KWARGS`  | Constant | A ready-made `**kwargs` parameter; flat mode uses it. |
""",
    )


# =============================================================================
# Step 4 — tools/parameters
# =============================================================================

def step_tools_parameters(p: Patcher) -> None:
    base = "tools/parameters"

    p.set_docstring(
        f"{base}/_validations/validate_default_matches_annotation.py",
        "validate_default_matches_annotation",
        "Check a default value against its annotation, in the clear cases only.\n\n"
        "The check runs only when the answer is certain: the default is given and\n"
        "is not `None`, and the annotation is a plain class. `Any`, unions,\n"
        "`Optional` and other typing constructs are not judged.\n\n"
        + args(
            "default_value: The default to check.",
            "annotation: The annotation to check it against.",
        )
        + "\n\nRaises:\n    ParamError: If the default is not an instance of the annotated class\n"
        "        (also catchable as `TypeError`).",
    )
    p.set_notes(
        f"{base}/_validations/validate_default_matches_annotation.py",
        """
# validate_default_matches_annotation — A Light Sanity Check

## Purpose
`create_keyword_parameter(name, annotation=int, default="x")` is almost
certainly a typo, and it is cheap to catch while the parameter is being built.

## Deliberately Light
Only a plain class annotation and a real default are judged. Judging
`list[int]`, `int | None` or a `Protocol` means reimplementing a type checker,
and a wrong "no" would block a valid signature. `None` is skipped because it is
the usual default of an optional parameter whatever its annotation says.

## Also a `TypeError`
`exception=TypeError` puts it into the MRO, so `except TypeError` still works.
""",
    )

    p.write(
        f"{base}/_validations/__init__.py",
        "from .validate_default_matches_annotation import validate_default_matches_annotation",
        """
# Parameter Validations Sub-Package

## Purpose
The sanity check behind the parameter creators. Plain imports, no `__all__`:
the package root decides what is public.

## Internal Components Registry

| Component                             | Type     | Description                                        |
| :------------------------------------ | :------- | :------------------------------------------------- |
| `validate_default_matches_annotation` | Function | A default must fit a plain class annotation.       |
""",
    )

    # --- creators ------------------------------------------------------------
    p.set_docstring(
        f"{base}/create_keyword_parameter.py", "create_keyword_parameter",
        "Create a keyword-only parameter.\n\n"
        "A keyword-only parameter can only be passed by name; it stands after\n"
        "`*args` (or a bare `*`) in a signature.\n\n"
        + args(
            "name: The parameter name.",
            "annotation: The annotation. Default: no annotation.",
            "default: The default value. Default: no default (required).",
            "_validate_call: Reserved switch of `@validate_call`. False skips the\n"
            "    validation of the arguments and the check of `default` against\n"
            "    `annotation`.",
        )
        + "\n\nReturns:\n    An `inspect.Parameter` of kind `KEYWORD_ONLY`.\n\n"
        "Raises:\n    ParamError: If `default` does not fit a plain class `annotation`.",
    )
    p.replace(
        f"{base}/create_keyword_parameter.py",
        "    # 1. Validations\n",
        "    # 1. A default that contradicts its annotation is refused (unless validation is off)\n",
    )
    p.replace(
        f"{base}/create_keyword_parameter.py",
        "    # 2. Create and return the parameter\n",
        "    # 2. Build the parameter\n",
    )
    p.set_notes(
        f"{base}/create_keyword_parameter.py",
        """
# create_keyword_parameter — A Keyword-Only Parameter in One Call

## Purpose
`inspect.Parameter("x", inspect.Parameter.KEYWORD_ONLY, default=1)` hides the
interesting part (the name and the default) behind the kind. This function says
only what a caller means.

## Keyword-Only Arguments
`annotation` and `default` must be named, so a call never has to be decoded by
position.

## Two Uses of `_validate_call`
It bypasses `@validate_call`'s own checks, and it also gates the default/annotation
check in the body, so one switch turns off every check of this function.
""",
    )

    p.set_docstring(
        f"{base}/create_positional_parameter.py", "create_positional_parameter",
        "Create a positional parameter.\n\n"
        "By default the parameter is ordinary (passed by position or by name);\n"
        "with `positional_only=True` it can only be passed by position.\n\n"
        + args(
            "name: The parameter name.",
            "annotation: The annotation. Default: no annotation.",
            "default: The default value. Default: no default (required).",
            "positional_only: If True, the parameter is positional-only.",
            "_validate_call: Reserved switch of `@validate_call`. False skips the\n"
            "    validation of the arguments and the check of `default` against\n"
            "    `annotation`.",
        )
        + "\n\nReturns:\n    An `inspect.Parameter` of kind `POSITIONAL_ONLY` or `POSITIONAL_OR_KEYWORD`.\n\n"
        "Raises:\n    ParamError: If `default` does not fit a plain class `annotation`.",
    )
    p.replace(
        f"{base}/create_positional_parameter.py",
        "    # 1. Validations\n",
        "    # 1. A default that contradicts its annotation is refused (unless validation is off)\n",
    )
    p.replace(
        f"{base}/create_positional_parameter.py",
        "    # 3. Create and return the parameter\n",
        "    # 3. Build the parameter\n",
    )
    p.set_notes(
        f"{base}/create_positional_parameter.py",
        """
# create_positional_parameter — A Positional Parameter in One Call

## Purpose
Spares the caller `inspect.Parameter("x", inspect.Parameter.POSITIONAL_OR_KEYWORD, ...)`.
One function covers both positional kinds, because the only difference is a
flag.

## `positional_only`
A flag instead of a second function: the two kinds share everything else, and
`positional_only=False` is the common case.

## Two Uses of `_validate_call`
It bypasses `@validate_call`'s own checks, and it also gates the default/annotation
check in the body, so one switch turns off every check of this function.
""",
    )

    p.write(
        f"{base}/__init__.py",
        "from .create_keyword_parameter import create_keyword_parameter\n"
        "from .create_positional_parameter import create_positional_parameter",
        """
# Parameter Creators Sub-Package

## Purpose
Short, readable constructors of `inspect.Parameter`. Plain imports, no
`__all__`: the package root decides what is public.

## Internal Components Registry

| Component                     | Type        | Description                                        |
| :---------------------------- | :---------- | :------------------------------------------------- |
| `create_keyword_parameter`    | Function    | A keyword-only parameter.                          |
| `create_positional_parameter` | Function    | A positional-only or ordinary positional parameter.|
| `_validations`                | Sub-package | The default-versus-annotation check.               |
""",
    )


# =============================================================================
# Step 5 — tools/operations
# =============================================================================

def step_tools_operations(p: Patcher) -> None:
    base = "tools/operations"

    # --- compose_signature: always validated, materialise once ---------------
    p.write(
        f"{base}/compose_signature.py",
        '''
from typing import Any, Iterable
import inspect
from simplibs.validate import validate_call
# Inners
from ._validations import (
    raise_signature_composition_value_error,
    raise_signature_composition_attribute_error,
    raise_signature_composition_type_error
)


@validate_call
def compose_signature(
    parameters: Iterable[inspect.Parameter],
    return_annotation: Any = inspect.Signature.empty,
    *,
    _validate_call: bool = True,
) -> inspect.Signature:
    """Create an `inspect.Signature` from parameters and a return annotation.

    The structure of the result is always checked by `inspect`: order of kinds,
    duplicate names, defaults.

    ARGS_PLACEHOLDER

    Returns:
        The new signature.

    Raises:
        ParamError: If `parameters` is not an iterable (also catchable as
            `TypeError`), contains something that is not a parameter (also
            `AttributeError`) or does not form a valid signature (also
            `ValueError`).
    """

    # 1. Read the parameters once: a generator would be empty for the error message
    try:
        params = tuple(parameters)
    except TypeError as e:
        raise_signature_composition_type_error(parameters, e)

    # 2. Signature composition (inspect validates the structure)
    try:
        return inspect.Signature(
            parameters=params,
            return_annotation=return_annotation,
        )

    # 3. Handle structural issues
    except ValueError as e:
        raise_signature_composition_value_error(params, e)

    # 4. Handle duck-typing failures
    except AttributeError as e:
        raise_signature_composition_attribute_error(params, e)

    # 5. Handle invalid types in the parameters or annotations
    except TypeError as e:
        raise_signature_composition_type_error(params, e)
'''.replace("    ARGS_PLACEHOLDER\n", "    " + args(
            "parameters: The parameters, in the order they are to appear.",
            "return_annotation: The return annotation. Default: none.",
            D_VALIDATE,
        ).replace("\n", "\n    ") + "\n"),
        """
# compose_signature — The One Place a Signature Is Built

## Purpose
Every operation of the library that ends in an `inspect.Signature` ends here, so
there is one set of errors for "these parameters do not form a signature".

## Always Validated
`inspect.Signature(..., __validate_parameters__=False)` is an undocumented
CPython argument. It would save a loop over a handful of parameters, and in
return a duplicate name would be merged silently and the three error branches
below would never run. `_validate_call` therefore controls only `@validate_call`;
the structure is checked every time.

## Materialised Once
`parameters` may be a generator. The first pass would empty it, and the error
would then show an empty collection instead of the parameters that failed. They
are read into a tuple first and that tuple is used for both the signature and
the message.

## Three Failures, Three Errors
| Raised by `inspect`  | Meaning                                    | Error raised                             |
| :------------------- | :----------------------------------------- | :--------------------------------------- |
| `ValueError`         | Wrong order, duplicate name, bad default   | `raise_signature_composition_value_error`|
| `AttributeError`     | An item has no `.name` (not a Parameter)   | `raise_signature_composition_attribute_error` |
| `TypeError`          | Not iterable, or unusable types            | `raise_signature_composition_type_error` |

## What It Does Not Catch
`(*a, *b)`: `inspect` accepts two variadics of one kind. `ParameterCollector`
prevents it before this function is reached.
""",
    )

    # --- get_signature -------------------------------------------------------
    p.set_docstring(
        f"{base}/get_signature.py", "get_signature",
        "Get the `inspect.Signature` of a callable.\n\n"
        + args("function: A function, method, class or other callable.", D_VALIDATE)
        + "\n\nReturns:\n    The signature of `function`.\n\n"
        "Raises:\n    ParamError: If the callable has no introspectable signature (also\n"
        "        catchable as `ValueError`), or is not a supported callable (also\n"
        "        `TypeError`).",
    )
    p.replace(f"{base}/get_signature.py", "    # 1. Signature introspection\n", "    # 1. Introspect\n")
    p.set_notes(
        f"{base}/get_signature.py",
        """
# get_signature — `inspect.signature` With a Readable Failure

## Purpose
`inspect.signature` raises a bare `ValueError` for built-ins such as `len` and a
bare `TypeError` for objects that are not callables. Both messages say little
about which argument was wrong. This wrapper turns them into `ParamError` cards
that name the object and suggest a way out.

## Both Original Types Survive
The errors carry the original type in their MRO, so code that already catches
`ValueError` or `TypeError` keeps working.

## Used by
`copy_signature`, `load_param_sources` and `resolve_return_annotation`, which
call it with `_validate_call=False` because they have checked the argument.
""",
    )

    # --- set_signature -------------------------------------------------------
    p.set_docstring(
        f"{base}/set_signature.py", "set_signature",
        "Attach a signature to a function through `__signature__`.\n\n"
        "The function itself is changed and returned; no wrapper is made.\n\n"
        + args(
            "function: The function to change.",
            "signature: The signature to attach.",
            D_VALIDATE,
        )
        + "\n\nReturns:\n    The same `function`, now reporting `signature` to `inspect`.",
    )
    p.set_notes(
        f"{base}/set_signature.py",
        """
# set_signature — Changing What `inspect` Reports

## Purpose
`inspect.signature` looks at `__signature__` first, so assigning it changes what
tools, IDEs and documentation generators see, while the code and the real
call behaviour stay as they are.

## No Wrapper
The function is modified in place. Where a separate callable is wanted (for
example one that survives `functools.wraps` of the original), use
`apply_signature_to_wraps`.

## Not Checked Further
The signature is not compared with what the function really accepts. That is the
caller's responsibility; this function only attaches.
""",
    )

    # --- operations/_validations ---------------------------------------------
    v = f"{base}/_validations"
    entries = {
        "raise_signature_composition_value_error": (
            "Raise the error for parameters that do not form a valid signature.",
            "parameters: The parameters that were being composed.",
            "caught_exception: The `ValueError` raised by `inspect.Signature`.",
            "# raise_signature_composition_value_error — Not a Valid Signature\n\n"
            "## Purpose\n"
            "The answer to a `ValueError` from `inspect.Signature(...)`: a wrong order\n"
            "of kinds, a duplicate name, a required parameter after an optional one.\n"
            "Raised by `compose_signature`.\n\n"
            "## Intercepting the `ValueError`\n"
            "`exception=caught_exception` keeps the original error in the MRO, so\n"
            "`except ValueError` still catches it.",
        ),
        "raise_signature_composition_attribute_error": (
            "Raise the error for an item that is not a parameter.",
            "parameters: The parameters that were being composed.",
            "caught_exception: The `AttributeError` raised by `inspect.Signature`.",
            "# raise_signature_composition_attribute_error — Something That Is Not a Parameter\n\n"
            "## Purpose\n"
            "`inspect.Signature` reads `.kind` and `.name` of every item. A string or\n"
            "a number in the collection fails there with an `AttributeError`, which says\n"
            "nothing about the collection. Raised by `compose_signature`.\n\n"
            "## Intercepting the `AttributeError`\n"
            "`exception=caught_exception` keeps the original error in the MRO.",
        ),
        "raise_signature_composition_type_error": (
            "Raise the error for parameters or annotations of an unusable type.",
            "parameters: The parameters that were being composed.",
            "caught_exception: The `TypeError` raised while composing.",
            "# raise_signature_composition_type_error — Wrong Kind of Input\n\n"
            "## Purpose\n"
            "Covers a collection that is not iterable and items or annotations of an\n"
            "unsupported type. Raised by `compose_signature`.\n\n"
            "## Intercepting the `TypeError`\n"
            "`exception=caught_exception` keeps the original error in the MRO.",
        ),
    }
    for name, (summary, a1, a2, notes) in entries.items():
        p.set_docstring(
            f"{v}/{name}.py", name,
            summary + "\n\n" + args(a1, a2)
            + "\n\nRaises:\n    ParamError: Always, with `caught_exception` as the intercepted exception.",
        )
        p.set_notes(f"{v}/{name}.py", notes)

    intro = {
        "raise_signature_introspection_value_error": (
            "Raise the error for a callable whose signature cannot be read.",
            "# raise_signature_introspection_value_error — No Signature to Read\n\n"
            "## Purpose\n"
            "Built-ins implemented in C often carry no signature metadata, and\n"
            "`inspect.signature` answers with a `ValueError`. Raised by `get_signature`.\n\n"
            "## Intercepting the `ValueError`\n"
            "`exception=caught_exception` keeps the original error in the MRO.",
            "ValueError",
        ),
        "raise_signature_introspection_type_error": (
            "Raise the error for an object that `inspect.signature` does not support.",
            "# raise_signature_introspection_type_error — Not Something to Introspect\n\n"
            "## Purpose\n"
            "`inspect.signature` answers with a `TypeError` for objects it cannot\n"
            "treat as callables. Raised by `get_signature`.\n\n"
            "## Intercepting the `TypeError`\n"
            "`exception=caught_exception` keeps the original error in the MRO.",
            "TypeError",
        ),
    }
    for name, (summary, notes, exc) in intro.items():
        p.set_docstring(
            f"{v}/{name}.py", name,
            summary + "\n\n"
            + args(
                "function: The object that was being introspected.",
                f"caught_exception: The `{exc}` raised by `inspect.signature`.",
            )
            + "\n\nRaises:\n    ParamError: Always, with `caught_exception` as the intercepted exception.",
        )
        p.set_notes(f"{v}/{name}.py", notes)

    p.write(
        f"{v}/__init__.py",
        "from .raise_signature_composition_attribute_error import raise_signature_composition_attribute_error\n"
        "from .raise_signature_composition_type_error import raise_signature_composition_type_error\n"
        "from .raise_signature_composition_value_error import raise_signature_composition_value_error\n"
        "from .raise_signature_introspection_type_error import raise_signature_introspection_type_error\n"
        "from .raise_signature_introspection_value_error import raise_signature_introspection_value_error",
        """
# Operations Validations Sub-Package

## Purpose
The errors of `get_signature` and `compose_signature`, one function per
message. Plain imports, no `__all__`: the package root decides what is public.

## Internal Components Registry

| Component                                     | Type     | Description                                    |
| :-------------------------------------------- | :------- | :--------------------------------------------- |
| `raise_signature_composition_attribute_error` | Function | An item is not a parameter.                    |
| `raise_signature_composition_type_error`      | Function | Input or annotation of an unusable type.       |
| `raise_signature_composition_value_error`     | Function | The parameters do not form a valid signature.  |
| `raise_signature_introspection_type_error`    | Function | An object `inspect.signature` does not support.|
| `raise_signature_introspection_value_error`   | Function | A callable without readable signature metadata.|
""",
    )

    p.write(
        f"{base}/__init__.py",
        "from .compose_signature import compose_signature\n"
        "from .get_signature import get_signature\n"
        "from .set_signature import set_signature",
        """
# Signature Operations Sub-Package

## Purpose
The three basic operations on signatures: read one, build one, attach one.
Plain imports, no `__all__`: the package root decides what is public.

## Internal Components Registry

| Component           | Type        | Description                                          |
| :------------------ | :---------- | :--------------------------------------------------- |
| `compose_signature` | Function    | Builds an `inspect.Signature`, always validated.     |
| `get_signature`     | Function    | Reads a signature with a readable failure.           |
| `set_signature`     | Function    | Attaches a signature through `__signature__`.        |
| `_validations`      | Sub-package | The errors of reading and building.                  |
""",
    )


# =============================================================================
# Step 6 — tools/modifiers
# =============================================================================

def step_tools_modifiers(p: Patcher) -> None:
    base = "tools/modifiers"

    # --- add_params_to_signature ---------------------------------------------
    rel = f"{base}/add_params_to_signature.py"
    p.replace(
        rel,
        "    # 1. Initialize collector with duplicate handling rules\n",
        "    # 1. Read the new parameters once: a generator would be empty for the error message\n"
        "    params_to_add = tuple(params_to_add)\n\n"
        "    # 2. Initialize collector with duplicate handling rules\n",
    )
    for old_n, new_n, text in (
        (7, 8, "Handle type mismatches during replacement"),
        (6, 7, "Handle structural issues"),
        (5, 6, "Construct the new signature from ordered parameters"),
        (4, 5, "Get ordered parameters"),
        (3, 4, "Add new parameters to the collector"),
        (2, 3, "Load existing signature parameters into the collector"),
    ):
        p.replace(rel, f"    # {old_n}. {text}\n", f"    # {new_n}. {text}\n")
    p.set_docstring(
        rel, "add_params_to_signature",
        "Create a new signature by adding parameters to an existing one.\n\n"
        "The result is always in a valid order, whatever the order of the input.\n"
        "The original signature is not changed.\n\n"
        + args(
            "signature: The signature to start from.",
            "params_to_add: The parameters to add.",
            D_ACCEPT,
            D_REPLACE,
            D_FLAT,
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A new `inspect.Signature` with the merged, ordered parameters.\n\n"
        "Raises:\n    ParamError: On a refused name collision, a required positional parameter\n"
        "        after an optional one, or a structure `inspect` rejects.",
    )
    p.set_notes(
        rel,
        """
# add_params_to_signature — Merge New Parameters Into a Signature

## Purpose
Adding a parameter by hand means finding its place: after the required ones,
before `*args`, never after `**kwargs`. The function hands that to the
collector, so the caller only says *what* to add.

## Order of Loading
The existing parameters go in first, the new ones second. With the default
`replace_double=True` a new parameter replaces an existing one of the same name;
with `False` the existing one stays.

## Only Three Options
`include_variadic` and `include_binding` are not offered: the signature is
taken as it is, nothing is meant to disappear from it.

## `signature.replace`
The result is made with `signature.replace(parameters=...)`, which keeps the
return annotation of the original.

## Materialised Once
`params_to_add` may be a generator. It is read into a tuple first, so the
collector and the error message see the same parameters.

## Defensive Branches
The collector already refuses duplicates and wrong order, so `inspect` rarely
has anything left to object to. The two `except` branches stay for the cases
nobody foresaw.
""",
    )

    # --- delete_params_from_signature ----------------------------------------
    rel = f"{base}/delete_params_from_signature.py"
    p.replace(rel, "    # 3. Load signature parameters into the collector\n",
              "    # 2. Load signature parameters into the collector\n")
    p.replace(rel, "    # 4. Retrieve the filtered and ordered parameters\n",
              "    # 3. Retrieve the filtered and ordered parameters\n")
    p.replace(rel, "    # 5. Construct and return the new signature\n",
              "    # 4. Construct and return the new signature\n")
    p.set_docstring(
        rel, "delete_params_from_signature",
        "Create a new signature without the named parameters.\n\n"
        "Names that are not in the signature are ignored. The original signature\n"
        "is not changed.\n\n"
        + args(
            "signature: The signature to start from.",
            "excluded_names: The names of the parameters to remove.",
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A new `inspect.Signature` without the excluded parameters.",
    )
    p.set_notes(
        rel,
        """
# delete_params_from_signature — Remove Parameters by Name

## Purpose
The collector already knows how to leave names out, so deleting is "load the
signature, with these names excluded".

## What Stays
The return annotation and every parameter that was not named, in the order
Python requires. Removing a parameter can never break the order, so no error
is possible for the order.

## Unknown Names Are Fine
Excluding a name that is not there does nothing. A delete that has nothing to
delete is already in the state the caller asked for.

## Other Collector Options
Not offered: nothing but the named parameters is meant to change.
""",
    )

    # --- replace_return_annotation_in_signature ------------------------------
    rel = f"{base}/replace_return_annotation_in_signature.py"
    p.set_docstring(
        rel, "replace_return_annotation_in_signature",
        "Create a new signature with another return annotation.\n\n"
        + args(
            "signature: The signature to start from.",
            "new_return_annotation: The new annotation: a type, a string, `None`, or\n"
            "    `inspect.Signature.empty` to remove it.",
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A new `inspect.Signature` with the same parameters.",
    )
    p.replace(rel, "    # 1. Create and return a new signature with updated return annotation\n",
              "    # 1. Same parameters, new return annotation\n")
    p.set_notes(
        rel,
        """
# replace_return_annotation_in_signature — Change Only the Return Type

## Purpose
`signature.replace(return_annotation=...)` is one line, and this function is a
named one: it says what is being done, and it is the counterpart of
`add_params_to_signature` and `delete_params_from_signature` for the part of a
signature that is not a parameter.

## Any Annotation Goes
The value is not interpreted. `None` is a real annotation (a function that
returns nothing); `inspect.Signature.empty` is the way to say "no annotation".
""",
    )

    # --- _validations --------------------------------------------------------
    v = f"{base}/_validations"
    p.write(
        f"{v}/raise_signature_structure_value_error.py",
        '''
from typing import Iterable, NoReturn
import inspect
from simplibs.exception import ParamError


def raise_signature_structure_value_error(
    params_to_add: Iterable[inspect.Parameter],
    caught_exception: ValueError
) -> NoReturn:
    """Raise the error for a result that `inspect` refuses as a signature.

    Args:
        params_to_add: The parameters that were being added.
        caught_exception: The `ValueError` raised by `Signature.replace`.

    Raises:
        ParamError: Always, with `caught_exception` as the intercepted exception.
    """

    raise ParamError(
        error_name = "SIGNATURE STRUCTURE ERROR",
        label = "params_to_add",
        value = params_to_add,
        expected = "parameters that form a valid Python signature",
        problem = "The resulting signature structure is invalid (e.g. invalid order or duplicate names).",
        how_to_fix = (
            "Check if the combination of existing and new parameters violates Python rules.",
            "Verify parameter order follows: POSITIONAL_ONLY, POSITIONAL_OR_KEYWORD, *args, KEYWORD_ONLY, **kwargs.",
            "Verify that no parameter name occurs twice.",
        ),
        context = "inspect.Signature.replace() — structural validation",
        exception = caught_exception,
    )
''',
        """
# raise_signature_structure_value_error — The Result Is Not a Signature

## Purpose
The answer to a `ValueError` from `Signature.replace` in
`add_params_to_signature`. The collector keeps order and names valid, so this
is a safety net rather than an everyday message.

## Intercepting the `ValueError`
`exception=caught_exception` keeps the original error in the MRO, so
`except ValueError` still catches it.
""",
    )
    p.set_docstring(
        f"{v}/raise_signature_type_error.py", "raise_signature_type_error",
        "Raise the error for parameters of an unusable type.\n\n"
        + args(
            "ordered_params: The parameters that were being put into the signature.",
            "caught_exception: The `TypeError` raised by `Signature.replace`.",
        )
        + "\n\nRaises:\n    ParamError: Always, with `caught_exception` as the intercepted exception.",
    )
    p.set_notes(
        f"{v}/raise_signature_type_error.py",
        """
# raise_signature_type_error — Something Is Not a Parameter

## Purpose
The answer to a `TypeError` from `Signature.replace` in
`add_params_to_signature`, for example an item that is not an
`inspect.Parameter`.

## Intercepting the `TypeError`
`exception=caught_exception` keeps the original error in the MRO, so
`except TypeError` still catches it.
""",
    )
    p.write(
        f"{v}/__init__.py",
        "from .raise_signature_structure_value_error import raise_signature_structure_value_error\n"
        "from .raise_signature_type_error import raise_signature_type_error",
        """
# Modifiers Validations Sub-Package

## Purpose
The errors of `add_params_to_signature`. Plain imports, no `__all__`: the
package root decides what is public.

## Internal Components Registry

| Component                                | Type     | Description                                  |
| :--------------------------------------- | :------- | :------------------------------------------- |
| `raise_signature_structure_value_error`  | Function | `inspect` refuses the resulting structure.   |
| `raise_signature_type_error`             | Function | An item has an unusable type.                |
""",
    )

    p.write(
        f"{base}/__init__.py",
        "from .add_params_to_signature import add_params_to_signature\n"
        "from .delete_params_from_signature import delete_params_from_signature\n"
        "from .replace_return_annotation_in_signature import replace_return_annotation_in_signature",
        """
# Signature Modifiers Sub-Package

## Purpose
Take a signature, return a changed copy: add parameters, delete parameters,
replace the return annotation. The original is never touched. Plain imports, no
`__all__`: the package root decides what is public.

## Internal Components Registry

| Component                                | Type        | Description                                    |
| :--------------------------------------- | :---------- | :--------------------------------------------- |
| `add_params_to_signature`                | Function    | Adds parameters and keeps the order valid.     |
| `delete_params_from_signature`           | Function    | Removes parameters by name.                    |
| `replace_return_annotation_in_signature` | Function    | Changes only the return annotation.            |
| `_validations`                           | Sub-package | The errors of `add_params_to_signature`.       |
""",
    )


# =============================================================================
# Step 7 — tools/__init__
# =============================================================================

def step_tools_init(p: Patcher) -> None:
    p.write(
        "tools/__init__.py",
        "from .modifiers import (\n    add_params_to_signature,\n    delete_params_from_signature,\n"
        "    replace_return_annotation_in_signature,\n)\n"
        "from .operations import (\n    compose_signature,\n    get_signature,\n    set_signature,\n)\n"
        "from .parameters import (\n    create_keyword_parameter,\n    create_positional_parameter,\n)",
        """
# Signature Tools Sub-Package

## Purpose
The small, independent building blocks: create a parameter, read / build /
attach a signature, change a signature. They do not depend on the orchestrators
or decorators above them. Plain imports, no `__all__`: the package root decides
what is public.

## Internal Components Registry

| Component    | Type        | Description                                                  |
| :----------- | :---------- | :----------------------------------------------------------- |
| `modifiers`  | Sub-package | Return a changed copy of a signature.                        |
| `operations` | Sub-package | Read, build and attach a signature.                          |
| `parameters` | Sub-package | Constructors of `inspect.Parameter`.                         |

## Where `load_param_sources` and `resolve_return_annotation` Went
They used to be exported from here. They serve only `create_signature`, so they
live next to it in `orchestrators/_helpers`.
""",
    )


# =============================================================================
# Step 8 — orchestrators
# =============================================================================

def step_orchestrators(p: Patcher) -> None:
    base = "orchestrators"

    # --- folder: _hepers -> _helpers -----------------------------------------
    if p.exists(f"{base}/_hepers") and not p.exists(f"{base}/_helpers"):
        p.move(f"{base}/_hepers", f"{base}/_helpers")
    h = f"{base}/_helpers"

    # --- the moved validation ------------------------------------------------
    old = "tools/parameters/_validations/raise_invalid_parameter_source_error.py"
    new = f"{h}/_validations/raise_invalid_parameter_source_error.py"
    if p.exists(old) and not p.exists(new):
        p.move(old, new)
    if not p.exists(new):
        raise PatchError(
            f"{new} not found. Move raise_invalid_parameter_source_error.py there "
            "(it is used only by load_param_sources) and run the script again."
        )
    p.replace(new, "SignatureCreator(*my_list)", "create_signature(*my_list)")
    p.set_docstring(
        new, "raise_invalid_parameter_source_error",
        "Raise the error for a source that is neither a parameter nor a callable.\n\n"
        + args(
            "index: The position of the source among the given sources.",
            "item: The source itself.",
        )
        + "\n\nRaises:\n    ParamError: Always (also catchable as `TypeError`).",
    )
    p.set_notes(
        new,
        """
# raise_invalid_parameter_source_error — Not a Source

## Purpose
`create_signature(*sources)` takes parameters and callables. Anything else (a
string, a list that was not unpacked) is named here by its position and type.
Raised by `load_param_sources`, which is the only place that needs it.

## Also a `TypeError`
`exception=TypeError` puts it into the MRO, so `except TypeError` still works.

## The Unpacking Hint
A list passed whole instead of unpacked is the most common cause, so the message
says `create_signature(*my_list)`.
""",
    )
    p.write(
        f"{h}/_validations/__init__.py",
        "from .raise_invalid_parameter_source_error import raise_invalid_parameter_source_error",
        """
# Orchestrator Helper Validations Sub-Package

## Purpose
The error of `load_param_sources`. Plain imports, no `__all__`: the package
root decides what is public.

## Internal Components Registry

| Component                              | Type     | Description                                         |
| :------------------------------------- | :------- | :-------------------------------------------------- |
| `raise_invalid_parameter_source_error` | Function | A source is neither a parameter nor a callable.     |
""",
    )

    # --- load_param_sources --------------------------------------------------
    rel = f"{h}/load_param_sources.py"
    p.replace(rel, "from ..operations import get_signature", "from ...tools.operations import get_signature")
    p.set_docstring(
        rel, "load_param_sources",
        "Load the parameters of every source into a collector.\n\n"
        + args(
            "collector: The collector to fill.",
            "param_sources: Parameters and callables, in the order they are loaded.",
            D_VALIDATE,
        )
        + "\n\nRaises:\n    ParamError: If a source is neither a parameter nor a callable, or if\n"
        "        the collector refuses a parameter.",
    )
    p.set_notes(
        rel,
        """
# load_param_sources — Turn Mixed Sources Into Collector Input

## Purpose
`create_signature` accepts parameters and callables side by side. This
function is the one place that tells them apart and feeds the collector.

## Order Is the Order Given
Sources are loaded one after another, so with `replace_double=True` a later
source wins a name collision. The caller controls priority by ordering.

## `Parameter` Before `callable`
An `inspect.Parameter` is not callable, but the order of the checks makes that
independent of any future change. Anything that is neither is an error naming
the position of the offender.
""",
    )

    # --- resolve_return_annotation -------------------------------------------
    rel = f"{h}/resolve_return_annotation.py"
    p.replace(rel, "from ..operations import get_signature", "from ...tools.operations import get_signature")
    p.set_docstring(
        rel, "resolve_return_annotation",
        "Turn a return source into the final return annotation.\n\n"
        + args(
            "return_source: `UNSET` for no annotation, a plain callable whose return\n"
            "    annotation is taken, or an annotation itself (a type, `None`, a string,\n"
            "    a union, a generic).",
            D_VALIDATE,
        )
        + "\n\nReturns:\n    The annotation, or `inspect.Signature.empty` for none.\n\n"
        "Raises:\n    ParamError: If the callable's signature cannot be read.",
    )
    p.set_notes(
        rel,
        """
# resolve_return_annotation — A Type or a Function to Copy It From

## Purpose
`create_signature(return_source=...)` accepts the annotation itself and, for
convenience, a function to take it from: `return_source=other_function`.

## How a Callable Is Told From an Annotation
A class is callable too, and so are `list[int]` and other generics, yet they
are annotations. A source counts as "a function to copy from" only if it is
callable, not a class and has no `__origin__`. Everything else, `None`
included, is used as the annotation.

## `UNSET`, Not `None`
`None` is a valid annotation (returns nothing), so "not given" needs a marker
of its own. It becomes `inspect.Signature.empty`.
""",
    )

    p.write(
        f"{h}/__init__.py",
        "from .load_param_sources import load_param_sources\n"
        "from .resolve_return_annotation import resolve_return_annotation",
        """
# Orchestrator Helpers Sub-Package

## Purpose
The two preparatory steps of `create_signature`. Plain imports, no `__all__`:
the package root decides what is public.

## Internal Components Registry

| Component                  | Type        | Description                                             |
| :------------------------- | :---------- | :------------------------------------------------------ |
| `load_param_sources`       | Function    | Feeds parameters and callables into a collector.        |
| `resolve_return_annotation`| Function    | Turns a return source into an annotation.               |
| `_validations`             | Sub-package | The error of `load_param_sources`.                      |
""",
    )

    # --- copy_signature ------------------------------------------------------
    rel = f"{base}/copy_signature.py"
    p.set_docstring(
        rel, "copy_signature",
        "Create a changed copy of a callable's signature.\n\n"
        "Parameters can be removed, added or replaced, and the return annotation\n"
        "changed, in one operation. The original is not touched.\n\n"
        + args(
            "function: The callable to copy the signature from.",
            "return_annotation: The new return annotation. `UNSET` keeps the original.",
            "extra_params: Parameters to add after the copied ones.",
            "excluded_names: Names of parameters to leave out.",
            D_ACCEPT,
            D_REPLACE,
            D_VARIADIC,
            D_BINDING,
            D_FLAT,
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A new `inspect.Signature`.\n\n"
        "Raises:\n    ParamError: If the signature cannot be read, a name collision is refused\n"
        "        or the order of the result is invalid.",
    )
    p.set_notes(
        rel,
        """
# copy_signature — One Callable's Signature, Modified

## Purpose
The common case of `create_signature`: start from one function, then adjust.
The original parameters are loaded first and `extra_params` second, so with
`replace_double=True` the extras win.

## `return_annotation` Is the Annotation Itself
Unlike `create_signature(return_source=...)` it takes no callable to copy from:
the source function is already the one being copied. `UNSET` keeps its own
annotation, so `None` can still be requested.

## Trusting Its Own Callers
Every inner call passes `_validate_call=False`. The arguments were checked by
this function's own `@validate_call`, so checking them again at every level
would only repeat the work.

## Used by
`signature_copy` and by anyone who wants the signature as an object.
""",
    )

    # --- create_signature ----------------------------------------------------
    rel = f"{base}/create_signature.py"
    p.replace(rel, "from ._hepers import load_param_sources, resolve_return_annotation",
              "from ._helpers import load_param_sources, resolve_return_annotation")
    p.set_docstring(
        rel, "create_signature",
        "Create a signature from any mix of parameters and callables.\n\n"
        "The sources are merged in the order given and the result is always in a\n"
        "valid order.\n\n"
        + args(
            "*param_sources: `inspect.Parameter` objects and callables. A callable\n"
            "    contributes all of its parameters.",
            "return_source: `UNSET` for no return annotation, a callable whose return\n"
            "    annotation is taken, or an annotation itself.",
            "excluded_names: Names of parameters to leave out.",
            D_ACCEPT,
            D_REPLACE,
            D_VARIADIC,
            D_BINDING,
            D_FLAT,
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A new `inspect.Signature`.\n\n"
        "Raises:\n    ParamError: If a source is neither a parameter nor a callable, a signature\n"
        "        cannot be read, a name collision is refused or the order is invalid.",
    )
    p.set_notes(
        rel,
        """
# create_signature — The Universal Entry Point

## Purpose
All other builders are special cases of this one: any number of parameters and
callables go in, one valid signature comes out.

## The Four Steps
| Step | Done by                     | What                                       |
| :--- | :-------------------------- | :----------------------------------------- |
| 1    | `ParameterCollector`        | Created with the exclusion and collision rules. |
| 2    | `load_param_sources`        | Loads every source in the order given.     |
| 3    | `resolve_return_annotation` | Decides the return annotation.             |
| 4    | `compose_signature`         | Builds and validates the result.           |

## Order Is Priority
With `replace_double=True` a later source wins a collision; with `False` the
earlier one stays. The caller controls priority by ordering the sources.

## Collisions Between Variadics
A second `*args` (or `**kwargs`) counts as a collision even under another name,
and is settled by the same rules.

## Trusting Its Own Callers
Every inner call passes `_validate_call=False`. The arguments were checked by
this function's own `@validate_call`.

## Used by
The `signature` decorator.
""",
    )

    p.write(
        f"{base}/__init__.py",
        "from .copy_signature import copy_signature\nfrom .create_signature import create_signature",
        """
# Signature Orchestrators Sub-Package

## Purpose
The high-level builders. They combine the collector with the tools into one
call. Plain imports, no `__all__`: the package root decides what is public.

## Internal Components Registry

| Component          | Type        | Description                                              |
| :----------------- | :---------- | :------------------------------------------------------- |
| `copy_signature`   | Function    | A changed copy of one callable's signature.              |
| `create_signature` | Function    | A signature from any mix of parameters and callables.    |
| `_helpers`         | Sub-package | Loading of sources and the return annotation.            |
""",
    )


# =============================================================================
# Step 9 — decorators
# =============================================================================

def step_decorators(p: Patcher) -> None:
    base = "decorators"

    # --- builders ------------------------------------------------------------
    rel = f"{base}/builders/apply_signature_to_wraps.py"
    p.replace(rel, "    # 1.\n    if inspect.iscoroutinefunction(function):",
              "    # 1. A coroutine function needs an async wrapper, so callers can still await it\n"
              "    if inspect.iscoroutinefunction(function):")
    p.replace(rel, "    # 2.\n    else:",
              "    # 2. Anything else gets a plain wrapper\n    else:")
    p.set_docstring(
        rel, "apply_signature_to_wraps",
        "Wrap a function in a transparent wrapper that reports another signature.\n\n"
        "The wrapper is async for a coroutine function and plain otherwise, and\n"
        "passes every call through unchanged.\n\n"
        + args(
            "function: The function to wrap.",
            "signature: The signature the wrapper reports to `inspect`.",
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A new function, with the metadata of `function` and `signature` as\n"
        "    its `__signature__`.",
    )
    p.set_notes(
        rel,
        """
# apply_signature_to_wraps — A Signature Without Touching the Original

## Purpose
`set_signature` changes the function it is given. A decorator should not: the
same function may be decorated twice, or used undecorated elsewhere. This
function makes a new callable that forwards to the original and carries the
signature.

## Sync and Async
For `async def` the wrapper is `async def` as well and awaits the original,
so `inspect.iscoroutinefunction(wrapper)` stays true and `await wrapper()`
keeps working. A plain wrapper around a coroutine function would return a
coroutine object and silently lose that.

## `__signature__` Beats `__wrapped__`
`functools.wraps` sets `__wrapped__`, which `inspect.signature` normally
follows to the original. It stops at an object that has `__signature__`, so the
assigned signature is the one reported.

## Behaviour Is Not Changed
Arguments are forwarded as they come. The signature describes the call, it does
not enforce it.
""",
    )

    rel = f"{base}/builders/create_signature_decorator.py"
    p.set_docstring(
        rel, "create_signature_decorator",
        "Create a decorator that gives a function a fixed signature.\n\n"
        + args("signature: The signature every decorated function will report.", D_VALIDATE)
        + "\n\nReturns:\n    A decorator. Applied to a function, it returns a wrapper made by\n"
        "    `apply_signature_to_wraps`.",
    )
    p.set_notes(
        rel,
        """
# create_signature_decorator — From a Signature to a Decorator

## Purpose
Both `signature_copy` and `signature_set` have a finished `inspect.Signature`
and need a decorator that applies it. This function is that last step, so the
two share it.

## `_validate_call` Is Forwarded
The switch is handed on to `apply_signature_to_wraps`, so one flag controls the
checks at creation and at decoration time.
""",
    )
    p.write(
        f"{base}/builders/__init__.py",
        "from .apply_signature_to_wraps import apply_signature_to_wraps\n"
        "from .create_signature_decorator import create_signature_decorator",
        """
# Decorator Builders Sub-Package

## Purpose
The two pieces the decorators are made of. Plain imports, no `__all__`: the
package root decides what is public.

## Internal Components Registry

| Component                   | Type     | Description                                           |
| :-------------------------- | :------- | :---------------------------------------------------- |
| `apply_signature_to_wraps`  | Function | A transparent wrapper that reports a given signature. |
| `create_signature_decorator`| Function | A decorator that applies a fixed signature.           |
""",
    )

    # --- signature -----------------------------------------------------------
    rel = f"{base}/signature.py"
    p.replace(rel, "from ..create_signature import create_signature",
              "from ..orchestrators import create_signature")
    p.set_docstring(
        rel, "signature",
        "Decorator factory that builds the signature of a function from several sources.\n\n"
        "The decorated function's own signature can be part of the result, merged\n"
        "with extra parameters and callables, filtered and reordered.\n\n"
        + args(
            "*params: Extra `inspect.Parameter` objects or callables to merge in.",
            "returns: `UNSET` for no annotation, a callable gives its return\n"
            "    annotation, anything else is used as the annotation.",
            "excepts: Names of parameters to leave out.",
            "use_func: If True, the decorated function's own parameters are part\n"
            "    of the result.",
            "func_first: If True, the function's parameters come before `*params`,\n"
            "    so `*params` win collisions. If False, the other way round.",
            D_ACCEPT,
            D_REPLACE,
            D_VARIADIC,
            D_BINDING,
            D_FLAT,
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A decorator that returns a wrapper reporting the assembled signature.\n\n"
        "Raises:\n    ParamError: When the decorator is created or applied, if a source is\n"
        "        invalid, a collision is refused or the order is invalid.",
    )
    p.set_notes(
        rel,
        """
# signature — Describe a Function's Signature From Several Sources

## Purpose
A wrapper usually looks like `(*args, **kwargs)`, and tools then see nothing.
`@signature(...)` assembles what the wrapper really accepts from the function
it wraps and from whatever else is listed.

## Where the Function Goes
With `use_func=True` the decorated function is added to the sources, in front
(`func_first=True`) or behind. Position is priority: with `replace_double=True`
the later source wins a collision.

## Why the Signature Is Built When the Decorator Is Applied
The decorated function is only known then, so `create_signature` runs inside
the inner `decorator`, not in the factory.

## Trusting Its Own Calls
The factory's arguments are checked by its own `@validate_call`. The inner calls
pass `_validate_call=False`.

## Related
`signature_copy` starts from one callable, `signature_set` attaches a finished
signature.
""",
    )

    # --- signature_copy ------------------------------------------------------
    rel = f"{base}/signature_copy.py"
    p.replace(rel, "from ..copy_signature import copy_signature",
              "from ..orchestrators import copy_signature")
    p.set_docstring(
        rel, "signature_copy",
        "Decorator factory that gives a function a changed copy of another's signature.\n\n"
        "A decorator form of `copy_signature`, with shorter parameter names.\n\n"
        + args(
            "base_func: The callable to copy the signature from.",
            "returns: The new return annotation. `UNSET` keeps the original.",
            "extras: Parameters to add after the copied ones.",
            "excepts: Names of parameters to leave out.",
            D_ACCEPT,
            D_REPLACE,
            D_VARIADIC,
            D_BINDING,
            D_FLAT,
            D_VALIDATE,
        )
        + "\n\nReturns:\n    A decorator that returns a wrapper reporting the copied signature.\n\n"
        "Raises:\n    ParamError: When the decorator is created, if the signature cannot be\n"
        "        read, a collision is refused or the order is invalid.",
    )
    p.set_notes(
        rel,
        """
# signature_copy — "Looks Like That Function, Plus a Little"

## Purpose
The typical wrapper takes the same arguments as the function it wraps, with a
few more or a few less. This decorator copies the signature of that function
and applies it to the wrapper.

## Built When the Decorator Is Created
Unlike `signature`, the source is `base_func`, which is known at once, so the
signature is made in the factory and every decorated function shares it.

## Shorter Names
`returns`, `extras` and `excepts` are the decorator spelling of
`return_annotation`, `extra_params` and `excluded_names`.

## Related
`copy_signature` is the same operation without the decorator.
""",
    )

    # --- signature_set -------------------------------------------------------
    rel = f"{base}/signature_set.py"
    p.set_docstring(
        rel, "signature_set",
        "Decorator factory that attaches a finished signature to a function.\n\n"
        "A decorator form of `set_signature`, but it wraps the function instead of\n"
        "changing it.\n\n"
        + args("signature: The signature to attach.", D_VALIDATE)
        + "\n\nReturns:\n    A decorator that returns a wrapper reporting `signature`.",
    )
    p.set_notes(
        rel,
        """
# signature_set — Attach a Signature You Already Have

## Purpose
When the signature is ready (built by hand, by `create_signature`, read from
another function), nothing needs to be assembled. This decorator only attaches
it.

## Wraps, Does Not Modify
Despite the name's likeness to `set_signature`, the decorated function itself is
left alone: a wrapper is returned (see `apply_signature_to_wraps`).

## Related
`signature` assembles from sources, `signature_copy` copies from one callable.
""",
    )

    p.write(
        f"{base}/__init__.py",
        "from .builders import apply_signature_to_wraps, create_signature_decorator\n"
        "from .signature import signature\n"
        "from .signature_copy import signature_copy\n"
        "from .signature_set import signature_set",
        """
# Signature Decorators Sub-Package

## Purpose
Decorators that give a function the signature it should report. Plain imports,
no `__all__`: the package root decides what is public.

## Internal Components Registry

| Component         | Type        | Description                                              |
| :---------------- | :---------- | :------------------------------------------------------ |
| `signature`       | Decorator   | Assembles a signature from several sources.              |
| `signature_copy`  | Decorator   | Copies another callable's signature, with changes.       |
| `signature_set`   | Decorator   | Attaches a finished signature.                           |
| `builders`        | Sub-package | `apply_signature_to_wraps` and `create_signature_decorator`. |
""",
    )


# =============================================================================
# Step 10 — package root
# =============================================================================

ROOT_NOTES = """
# simplibs.signature — Build, Copy and Attach Function Signatures

## Purpose
A wrapper that takes `(*args, **kwargs)` hides what it really accepts from IDEs,
documentation tools and `inspect`. This package builds the signature the wrapper
should report: from parameters, from other functions or from both, merged in a
valid order, and attaches it.

## Public API
This file is the only place where the public API is decided (`__all__`); every
sub-package uses plain imports.

| Name                                     | Type      | Description                                            |
| :--------------------------------------- | :-------- | :----------------------------------------------------- |
| `create_signature`                       | Function  | A signature from any mix of parameters and callables.  |
| `copy_signature`                         | Function  | A changed copy of one callable's signature.            |
| `signature`                              | Decorator | Assembles a signature from several sources.            |
| `signature_copy`                         | Decorator | Copies another callable's signature, with changes.     |
| `signature_set`                          | Decorator | Attaches a finished signature.                         |
| `ParameterCollector`                     | Class     | Collects parameters into one valid, ordered set.       |
| `get_signature`                          | Function  | Reads a signature with a readable failure.             |
| `set_signature`                          | Function  | Attaches a signature through `__signature__`.          |
| `compose_signature`                      | Function  | Builds an `inspect.Signature`, always validated.       |
| `add_params_to_signature`                | Function  | A copy of a signature with parameters added.           |
| `delete_params_from_signature`           | Function  | A copy of a signature without the named parameters.    |
| `replace_return_annotation_in_signature` | Function  | A copy of a signature with another return annotation.  |
| `create_positional_parameter`            | Function  | A positional-only or ordinary parameter.               |
| `create_keyword_parameter`               | Function  | A keyword-only parameter.                              |
| `apply_signature_to_wraps`               | Function  | A transparent wrapper reporting a given signature.     |
| `create_signature_decorator`             | Function  | A decorator that applies a fixed signature.            |
| `ARGS`, `KWARGS`                         | Constants | Ready-made `*args` and `**kwargs` parameters.          |

## Internal Components Registry

| Component       | Type        | Description                                                  |
| :-------------- | :---------- | :----------------------------------------------------------- |
| `collector`     | Sub-package | `ParameterCollector`: exclusion, collisions and order.       |
| `constants`     | Sub-package | `ARGS` and `KWARGS`.                                         |
| `decorators`    | Sub-package | The three decorators and the builders they are made of.      |
| `orchestrators` | Sub-package | `create_signature` and `copy_signature`.                     |
| `tools`         | Sub-package | Parameter creators, signature operations and modifiers.      |

## How the Layers Fit
`decorators` use `orchestrators`; `orchestrators` use the `collector` and
`tools.operations`; `tools.modifiers` use the `collector`. Nothing points back
up, so every layer can be used and tested without the ones above it.

## Rules Shared by Every Builder
The same options mean the same thing in `create_signature`, `copy_signature`, the
decorators and (where offered) the modifiers.

| Option             | Meaning                                                                  |
| :----------------- | :----------------------------------------------------------------------- |
| `accept_double`    | If False, a name collision raises `ParamError`.                          |
| `replace_double`   | Who wins a collision: the later parameter (True) or the earlier one.     |
| `include_variadic` | If False, every `*args` and `**kwargs` is left out, whatever its name.   |
| `include_binding`  | If False, parameters named `self` and `cls` are left out.                |
| `flat_to_kwargs`   | Everything keyword-only; `*args` dropped, all `**kwargs` merged into one.|

A signature holds one `*args` and one `**kwargs`. A second one counts as a
collision even under another name. With `replace_double=False` flat mode keeps
both colliding parameters and renames the later one to `name_1`, `name_2`, ...

## `_validate_call`
Every public function is decorated with `@validate_call` and has the reserved
keyword `_validate_call`. False skips the validation of that call's arguments.
Internal calls pass False, because the outermost call has already validated them.
It never changes what a function does with valid input. `compose_signature` is
the example: the structure of the result is always checked.

## Where an Error Points
Every error is a `ParamError` from `simplibs-exception`. It leaves all simplibs
frames out of the reported location, so the message points at the code that
called the library; only if no other frame is left does it fall back to the
last one. That is why no file here sets `skip_locations`. Where an error wraps
a standard one (`ValueError`, `TypeError`, `SyntaxError`, ...), the standard type
is in its MRO and existing `except` clauses keep working.
"""


def step_root(p: Patcher) -> None:
    p.write(
        "__init__.py",
        '''
from .collector import ParameterCollector
from .constants import (
    ARGS,
    KWARGS,
)
from .decorators import (
    apply_signature_to_wraps,
    create_signature_decorator,
    signature,
    signature_copy,
    signature_set,
)
from .orchestrators import (
    copy_signature,
    create_signature,
)
from .tools import (
    add_params_to_signature,
    compose_signature,
    create_keyword_parameter,
    create_positional_parameter,
    delete_params_from_signature,
    get_signature,
    replace_return_annotation_in_signature,
    set_signature,
)


__all__ = [
    # Builders
    "create_signature",
    "copy_signature",
    # Decorators
    "signature",
    "signature_copy",
    "signature_set",
    # Parameter collector
    "ParameterCollector",
    # Signature operations
    "get_signature",
    "set_signature",
    "compose_signature",
    # Signature modifiers
    "add_params_to_signature",
    "delete_params_from_signature",
    "replace_return_annotation_in_signature",
    # Parameter creators
    "create_positional_parameter",
    "create_keyword_parameter",
    # Decorator builders
    "apply_signature_to_wraps",
    "create_signature_decorator",
    # Constants
    "ARGS",
    "KWARGS",
]
''',
        ROOT_NOTES,
    )


# =============================================================================
# Main
# =============================================================================

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--root", type=Path, default=None, help="path of the signature package")
    parser.add_argument("--dry-run", action="store_true", help="report only, write nothing")
    parser.add_argument("--verbose", action="store_true", help="also list changes that were already in place")
    options = parser.parse_args()

    root = options.root or (Path(__file__).resolve().parent / "src" / "simplibs" / "signature")
    if not root.is_dir():
        print(f"Package folder not found: {root}")
        return 2

    patcher = Patcher(root, dry_run=options.dry_run)
    steps = (
        step_orchestrators,       # first: renames _hepers -> _helpers, moves the source validation
        step_collector_constants,
        step_collector_methods,
        step_collector_class,
        step_constants,
        step_tools_parameters,
        step_tools_operations,
        step_tools_modifiers,
        step_tools_init,
        step_decorators,
        step_root,
    )
    try:
        for step in steps:
            step(patcher)
    except PatchError as error:
        print(f"\nSTOPPED: {error}")
        print("Nothing after this point was applied." if not options.dry_run else "")
        return 1

    mode = "DRY RUN — nothing written" if options.dry_run else "APPLIED"
    print(f"{mode}: {len(patcher.changed)} changes, {len(patcher.unchanged)} already in place.\n")
    for line in patcher.changed:
        print(f"  changed    {line}")
    if patcher.unchanged and options.verbose:
        for line in patcher.unchanged:
            print(f"  unchanged  {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
