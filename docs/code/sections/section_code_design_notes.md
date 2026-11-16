# 📝 Guide: Code — `_DESIGN_NOTES` in detail

Detail for [chapters 9 and 10 of the code guide](../README_GUIDE_CODE.md#10-_design_notes). The notes below are
copied from real files; each shows one shape.

---

## 🧭 Table of Contents

* [A rule](#a-rule)
* [An action](#an-action)
* [A constant and a preset](#a-constant-and-a-preset)
* [The notes of an `__init__.py`](#the-notes-of-an-__init__py)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

---

## A rule

`rules/predicates/numeric/IsInteger.py`. A rule has fixed themes: how it executes, how its error card is made,
how it fits the rest of the system.

```python
_DESIGN_NOTES = """
# IsInteger — Strict Integer Validation Rule

## Purpose
The `IsInteger` rule validates that an input value is an `int`, explicitly
excluding `bool`.

---

## 1. Execution Rationale & Safeguards

* **Boolean Exclusion:**
  Evaluates `isinstance(value, int) and not isinstance(value, bool)` to
  prevent `True`/`False` from passing as integers.

---

## 2. Exception Card Design

* **Error Classification:** Uses `IS_INTEGER_ERROR` wrapping a
  `TypeError`.
* **Fix Guidance:** Clarifies that booleans are excluded.

---

## 3. Ecosystem Integration

* **Internal `is_integer` / `is_non_negative_integer` Helpers:**
  Exposes `is_integer = IsInteger().is_valid` and a standalone
  `is_non_negative_integer()` at module level, mirroring the pattern used
  by other primitive-type rules (`is_number`, `is_primitive_number`,
  `is_container`). Other rule constructors (`HasLength`, `IsPi`,
  `DivisibleBy`, `HasRemainder`) import these for fast internal parameter
  checks without instantiating a new `IsInteger()` each time.

---

## 4. Description

`describe()` returns "int" — the type name (booleans are excluded, as always). A short fragment that containers and
the typing layer compose into larger texts ("not int", "int | ..."); the
longer sentence form stays in `expected` of the failure card.

## Notes
* A previous revision left a broken draft (`is_non_negative_integer =
  deff(...)`) between two working definitions of this function. `deff`
  was never a real function, so importing this module would have raised
  `NameError` at import time, breaking the entire `numeric` sub-package.
  That dead/broken code has been removed; only the final, clean
  implementation remains.
"""
```

## An action

`file/actions/write/WriteText.py` (the sibling of `WriteTextTo`). Short: what it is for, the shape, and the
warning that it changes the disk.

```python
_DESIGN_NOTES = """
# WriteText — Action Over `write_text`

## Purpose
`ReadText() >> transform >> WriteText(path=target)` — the text is the pipeline value, the destination is configuration.

## Shape
Main input: `text`. Content in, the written `Path` out. Sibling: `WriteTextTo` (the path flows, the text is configuration).

## Changes the Disk
This action writes, copies, moves or deletes.
"""
```

## A constant and a preset

```python
_DESIGN_NOTES = """
# GENERATED_MARKER — "This File Is Our Own Output"

## Purpose
An extraction that lands inside its own source folder would be read again on
the next run. The path alone is not enough: the `unique` policy makes
`extraction (1).md` and `backup` makes a backup file. The marker identifies
an output whatever its name is.

## Where It Is Written
In the first lines of every output, in every format (an HTML comment in
Markdown, a comment line in plain text).
"""
```

```python
_DESIGN_NOTES = """
# CLEANUP_WHITESPACE — the Tidy Pass as One Step

## Purpose
`ReadText() >> RemoveMatches(pattern="# ") >> CLEANUP_WHITESPACE` — the usual
last pass after other steps left holes.

## One Object, Many Uses
It is a built chain, so it is created once and used wherever it is needed
(it holds no state). The function form is `cleanup_whitespace`; both give the same text.
"""
```

## The notes of an `__init__.py`

**A sub-package** (`text/logic/keep/__init__.py`). The table lists everything inside it.

```python
_DESIGN_NOTES = """
# Keep Logic Sub-Package

## Purpose
Functions that keep only a chosen part of a text and drop the rest: matches,
lines, a range of lines, the part between two markers.

## Internal Components Registry

| Component              | Type     | Description                                                      |
| :--------------------- | :------- | :--------------------------------------------------------------- |
| `keep_between`         | Function | Keeps the parts between a start marker and an end marker.        |
| `keep_line_range`      | Function | Keeps lines `start` to `end` (counted from 1, both included).    |
| `keep_lines_matching`  | Function | Keeps whole lines that contain a match.                          |
| `keep_matches`         | Function | Keeps only the matches themselves, joined with a separator.      |

## Layering & Design
- The mirror of `remove`: `keep_lines_matching` and `remove_lines_matching` split a text exactly in two.
"""
```

**A standalone domain** (`path/rules/__init__.py`). It has `__all__`, and the notes say so.

```python
_DESIGN_NOTES = """
# Path Rules Sub-Package

## Purpose
`Rule` classes for paths: filters for scanners (`include_filter`,
`exclude_filter`, `filter_paths`), annotations for `@validate_call`
(`validated_type(Path, IsDir())`) and pipeline gates (`IsDir() >> CollectFiles()`).
Each is a thin wrapper over a function in `checks/` or a pathlib call.

## Two Groups
* `lexical/` — judge the path's *text*. Cheap; safe to run per entry.
* `filesystem/` — ask the disk. One or two syscalls per call.

## Composition
Combine them with the usual operators: `IsFile() & HasSuffix(".py") & ~IsHidden()`.
The description of that rule reads `existing file & suffix '.py' & not hidden path`.

## Domain Folder: `__all__`
As the other domain folders, this package defines `__all__` (the public
rules); the sub-packages and helpers are importable but not part of it.
"""
```

**The root** (`path/__init__.py`). It says what it exports and, just as important, what it leaves out on purpose.

```python
_DESIGN_NOTES = """
# simplibs-path — Package Root

## Purpose
Safe, composable work with paths and directory trees: normalize, check,
ensure and scan — as plain functions, as `Rule`s, and as pipeline `Action`s.

## What the Root Exports
Everything from the four logic sub-packages of `logic/`
(`transformers`, `checks`, `ensure`, `scanners`) and the three public
types of `annotations/`:

    from simplibs.path import collect_files, normalize_path, PathLike

## What the Root Deliberately Does NOT Export
* **`rules/` and `actions/`** — domain folders with their own `__all__`,
  imported through their domain:

      from simplibs.path.rules import HasSuffix, IsFile
      from simplibs.path.actions import CollectFiles

  Twenty-nine class names would drown the thirty-odd functions, and a
  `Rule` and an `Action` are different kinds of thing that should stay
  visibly different at the import line.
* **`ScanEntry`** — the walker's internal result type; it never appears in
  a public signature.

## Why the Three Types ARE Exported
`PathLike`, `PathPredicate` and `RecursionDepth` are annotations meant for
the caller's own signatures (`def load(path: PathLike) -> ...`), always used
together with the functions. They are few, tiny and unambiguous — unlike
the rules and actions — so the root is the natural place for them. They stay
importable from `simplibs.path.annotations` as well.

## `__all__`
Defined here and in the domain folders (`rules`, `actions`) only; the
sub-packages below export by plain imports.
"""
```

[🔼 Back to Top](#-guide-code--_design_notes-in-detail)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

