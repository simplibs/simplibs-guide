"""Apply the documentation, changelog and version changes for simplibs-validate 0.4.0.

Run from the project root (the folder that contains pyproject.toml):

    python apply_docs_changes.py --dry-run     # only report what would change
    python apply_docs_changes.py               # apply

What it touches (each change is anchored on exact existing text):

    pyproject.toml          version 0.3.2 -> 0.4.0
    CHANGELOG.md            new [0.4.0] entry above [0.3.2]
    README.md               validate_call bullet in the Decorators section
    README_DECORATORS.md    new "Variadic parameters" paragraph, extended
                            "One-shot iterators" paragraph, decorator call form

Safety:
    * Nothing is written unless EVERY anchor in EVERY file matches exactly once.
    * A file whose change is already present is skipped (safe to run twice).
    * Line endings of each file (CRLF / LF) are preserved.
"""

import argparse
import sys
from pathlib import Path

VERSION_OLD = "0.3.2"
VERSION_NEW = "0.4.0"
RELEASE_DATE = "2026-11-07"

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".idea", "dist", "build"}


# ============================================================================
# Replacement texts
# ============================================================================

CHANGELOG_ENTRY = f"""## [{VERSION_NEW}] - {RELEASE_DATE}

### ⚠️ Breaking Changes

* **`*args: X` and `**kwargs: X` now annotate each item / value**, as in ordinary Python typing.
  Previously the rule built from `X` was applied to the whole tuple / dict, so such a parameter
  could not be written naturally and the only way out was a wrapper annotation such as
  `*args: tuple[X, ...]`. Code that uses that workaround must drop the wrapper
  (`*args: X`) — with the new behavior `tuple[X, ...]` would mean "every item is itself a tuple".
  Unannotated `*args` / `**kwargs` are still skipped, exactly as before.

### ✨ Added

* `validate_call(materialize_iterators=False)` — opt-in alternative to rejecting one-shot
  iterators. When `True`, a generator, `map`, `iter(...)` or similar passed to a parameter
  annotated `Iterable[T]` (also `Iterable[T] | None` and `Annotated[...]`) is consumed once and
  the function receives it as a `tuple`, so its items are still validated. Default behavior is
  unchanged: such iterators are rejected. Details:
  * only `Iterable[T]` parameters are converted — a plain `Iterable`, collections, and
    everything else pass through untouched, so a function that wants a lazy iterator keeps it;
  * with `_validate_call=False` nothing is converted;
  * enabling the flag when no validated parameter is annotated `Iterable[T]` raises a
    `ParamError` (`VALIDATE_CALL_NO_ITERABLE_PARAM_ERROR`) when the decorator is applied,
    so the flag can never silently do nothing.
* Internal helpers in `validate_call/_helpers/`: `resolve_parameter_annotation`,
  `find_iterable_parameters`, `materialize_iterator_arguments`; and the diagnostic helper
  `raise_no_iterable_parameter` in `validate_call/_validations/` — each with its own test.

### 🐛 Fixed

* `validate_call` validated variadic parameters against the whole `args` tuple / `kwargs` dict
  instead of each item, so `*args: int` or `*sources: A | B` always failed.

### 🔄 Changed

* Project tooling: `setuptools>=77.0.3` in `[build-system]`, `pytest-cov` added to the `dev`
  extra, coverage configuration and `-rs` in pytest options; a tests status badge in the README.

### 📋 Improved

* Test suite for `validate_call` and its helpers extended: variadic parameters, default
  `Iterable[T]` rejection, `materialize_iterators` (sync and async), and the decoration-time
  guard; known limits are covered by tests as well.

### 📚 Documentation

* `README_DECORATORS.md` documents variadic parameters and `materialize_iterators`; the main
  README mentions both. `_DESIGN_NOTES` of `validate_call` and its helpers updated.

---

"""

README_OLD = """  value) against its own type annotations, on every call. Supports selective
  validation (`check`), extra constraints (`overrides`), and a per-call bypass switch.
"""
README_NEW = """  value) against its own type annotations, on every call. Supports selective
  validation (`check`), extra constraints (`overrides`), a per-call bypass switch,
  natural `*args` / `**kwargs` annotations, and an opt-in `materialize_iterators`
  that turns one-shot iterators into tuples instead of rejecting them.
"""

DECORATORS_CALL_FORM_OLD = "`@validate_call(check=..., overrides=..., check_return=...)`"
DECORATORS_CALL_FORM_NEW = (
    "`@validate_call(check=..., overrides=..., check_return=..., materialize_iterators=...)`"
)

DECORATORS_ITER_OLD = """**One-shot iterators.** An `Iterable[T]` annotation checks the value item by item, which
would consume a generator, so it is **rejected** with a clear error rather than passed on
exhausted. To accept a generator, annotate plain `Iterable`; to have its items checked,
pass a `list`/`tuple`/`set` (or annotate `Collection[T]`).
"""

DECORATORS_VARIADIC_AND_ITER_NEW = """**Variadic parameters.** For `*args: X` and `**kwargs: X`, the annotation describes each
individual item or value, exactly as in ordinary Python typing — so
`*sources: inspect.Parameter | Callable` simply means that every positional argument must be
one of those, with no `tuple[...]` wrapper (and no forced bare `*`) needed to satisfy either
the validator or your type checker. Internally the annotation becomes `tuple[X, ...]` /
`dict[str, X]` before the rule is built. An entry in `overrides` for such a parameter applies
to the *whole* tuple or dict — the value the function body sees — which is what makes
collection-level rules such as "at least one argument" (`HasLength(min_length=1)`) possible;
per-item rules go inside `ForEach(...)`. Unannotated `*args` / `**kwargs` are skipped like any
other unannotated parameter.

**One-shot iterators.** An `Iterable[T]` annotation checks the value item by item, which
would consume a generator, so it is **rejected** with a clear error rather than passed on
exhausted. To accept a generator without checking its items, annotate plain `Iterable` (it is
passed on lazily and untouched); to have its items checked, pass a `list`/`tuple`/`set` (or
annotate `Collection[T]`).

If you want to accept generators *and* have their items checked, opt in with
`@validate_call(materialize_iterators=True)`. A one-shot iterator passed to an `Iterable[T]`
parameter (also `Iterable[T] | None`, or inside `Annotated[...]`) is then consumed once,
validated, and handed to the function as a `tuple`. Because the default stays "reject", the
conversion always happens by your explicit choice and never silently. Worth knowing:

* only parameters annotated `Iterable[T]` are converted — a plain `Iterable` stays lazy, and
  lists, sets, ranges and other re-iterable values are passed through unchanged;
* with `_validate_call=False` nothing is validated and nothing is converted;
* an infinite or very large generator will hang or fill memory, as with any `tuple(...)`;
* the flag on a function with no `Iterable[T]` parameter to act on (for example because
  `check` excludes it) raises a `ParamError` when the decorator is applied;
* not covered: `Iterable[T]` nested inside another annotation (`list[Iterable[int]]`),
  `*xs: Iterable[int]`, and string (forward-reference) annotations.
"""


# ============================================================================
# Machinery
# ============================================================================

def find_file(root: Path, name: str, preferred: tuple[str, ...] = ()) -> Path:
    """Locate a project file by name (preferred locations first, then a search)."""
    for rel in preferred:
        candidate = root / rel
        if candidate.is_file():
            return candidate
    found = [
        p for p in root.rglob(name)
        if p.is_file() and not (set(p.relative_to(root).parts) & SKIP_DIRS)
    ]
    if len(found) == 1:
        return found[0]
    if not found:
        raise SystemExit(f"ERROR: {name} not found under {root}")
    listing = "\n  ".join(str(p) for p in found)
    raise SystemExit(f"ERROR: {name} is ambiguous, found:\n  {listing}")


def read_text(path: Path) -> tuple[str, str]:
    """Return (text normalised to LF, original newline style)."""
    raw = path.read_bytes().decode("utf-8")
    newline = "\r\n" if "\r\n" in raw else "\n"
    return raw.replace("\r\n", "\n"), newline


def replace_once(text: str, old: str, new: str, label: str) -> str:
    """Replace `old` with `new`, requiring exactly one occurrence."""
    count = text.count(old)
    if count != 1:
        raise SystemExit(f"ERROR: anchor for '{label}' matched {count} times (expected 1).")
    return text.replace(old, new)


def plan_pyproject(text: str) -> str | None:
    if f'version = "{VERSION_NEW}"' in text:
        return None
    return replace_once(text, f'version = "{VERSION_OLD}"', f'version = "{VERSION_NEW}"', "pyproject version")


def plan_changelog(text: str) -> str | None:
    if f"## [{VERSION_NEW}]" in text:
        return None
    anchor = f"## [{VERSION_OLD}] - 2026-10-15\n"
    return replace_once(text, anchor, CHANGELOG_ENTRY + "---\n\n" + anchor, "changelog entry")


def plan_readme(text: str) -> str | None:
    if "materialize_iterators" in text:
        return None
    return replace_once(text, README_OLD, README_NEW, "README validate_call bullet")


def plan_decorators(text: str) -> str | None:
    if "materialize_iterators" in text:
        return None
    text = replace_once(text, DECORATORS_CALL_FORM_OLD, DECORATORS_CALL_FORM_NEW, "decorator call form")
    text = replace_once(text, DECORATORS_ITER_OLD, DECORATORS_VARIADIC_AND_ITER_NEW, "one-shot iterators paragraph")
    return text


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true", help="report only, write nothing")
    parser.add_argument("--root", default=".", help="project root (default: current directory)")
    args = parser.parse_args()

    root = Path(args.root).resolve()
    if not (root / "pyproject.toml").is_file():
        raise SystemExit(f"ERROR: {root} does not look like the project root (no pyproject.toml).")

    targets = [
        (find_file(root, "pyproject.toml", ("pyproject.toml",)), plan_pyproject),
        (find_file(root, "CHANGELOG.md", ("CHANGELOG.md",)), plan_changelog),
        (find_file(root, "README.md", ("README.md",)), plan_readme),
        (find_file(root, "README_DECORATORS.md", ("docs/decorators/README_DECORATORS.md",)), plan_decorators),
    ]

    # 1. Plan everything first — a failed anchor aborts before any file is written
    planned: list[tuple[Path, str, str]] = []
    for path, plan in targets:
        text, newline = read_text(path)
        new_text = plan(text)
        if new_text is None:
            print(f"SKIP   {path.relative_to(root)} (already up to date)")
        else:
            planned.append((path, new_text, newline))
            print(f"CHANGE {path.relative_to(root)}")

    if args.dry_run:
        print("\nDry run — nothing written.")
        return

    # 2. Write, preserving each file's own newline style
    for path, new_text, newline in planned:
        path.write_bytes(new_text.replace("\n", newline).encode("utf-8"))
    print(f"\nDone: {len(planned)} file(s) updated.")


if __name__ == "__main__":
    sys.exit(main())
