# 🛡️ Guide: Code — validation and exceptions in detail

Detail for [chapter 7 of the code guide](../README_GUIDE_CODE.md#7-validation-and-exceptions). The chapter gives
the rules; this page shows each piece in a real file and lists the fields and categories of the error card.

---

## 🧭 Table of Contents

* [A `raise_…` function](#a-raise_-function)
* [A `validate_…` function](#a-validate_-function)
* [When a validation is one file, and when two](#when-a-validation-is-one-file-and-when-two)
* [The fast path](#the-fast-path)
* [`@validate_call` and `_validate_call=False`](#validate_call-and-_validate_callfalse)
* [The error card](#the-error-card)
* [Which exception](#which-exception)
* [`exception=`: a class or a caught error](#exception-a-class-or-a-caught-error)
* [`error_name`](#error_name)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

---

## A `raise_…` function

It has no condition. It builds the message and raises. It is a file of its own when it pays for it (see
[below](#when-a-validation-is-one-file-and-when-two)). `signature/collector/_methods/_validations/
raise_duplicate_parameter_error.py`:

```python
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
        error_name="DUPLICATE_PARAMETER_ERROR",
        label="param.name",
        value=param.name,
        expected="a unique parameter name",
        problem=problem,
        how_to_fix=(
            f"Ensure that the parameter name '{param.name}' is unique within the signature.",
            "If you intend to overwrite existing parameters, set 'accept_double=True' in the collector.",
            "Check if you are accidentally adding the same source or function multiple times.",
        ),
        exception=ValueError,
    )


_DESIGN_NOTES = """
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
"""
```

The shape is always the same: **1.** put together what is specific (here the `problem`, which differs for two
cases); **2.** raise the card with all its fields. The return type is `NoReturn`, and the docstring says
`Raises: ParamError: Always`.

## A `validate_…` function

It checks a condition: it returns quietly when the value is fine and raises when it is not. The first step is
a fast guard for the happy path, and the rest builds the error.
`rules/predicates/_init_validators/shared_validators/validate_param_is_integer.py`:

```python
from typing import Any
from simplibs.exception import ParamError

_PARAM_CONFIG: dict[str, dict[str, str]] = {
    "DivisibleBy.divisor": {
        "example": "DivisibleBy(divisor=5)",
        "fix": "Provide an non-zero integer divisor.",
    },
    "HasRemainder.divisor": {
        "example": "DivisibleBy(divisor=5)",
        "fix": "Provide an non-zero integer divisor.",
    },
    "HasRemainder.remainder": {
        "example": "HasRemainder(divisor=5, remainder=2)",
        "fix": "Provide an integer remainder.",
    },
}


def validate_param_is_integer(
    rule_name: str,
    param_name: str,
    value: Any,
) -> None:
    """Check that a parameter is of type int (excluding bool)."""

    # 1. Fast type-validity check (happy-path guard)
    if isinstance(value, int) and not isinstance(value, bool):
        return

    # 2. Prepare data based on the lookup key
    lookup_key = f"{rule_name}.{param_name}"
    config = _PARAM_CONFIG.get(
        lookup_key,
        {
            "example": f"{rule_name}(5)",
            "fix": "Provide an integer value (booleans are excluded).",
        },
    )

    # 3. Build and raise the exception
    raise ParamError(
        error_name="PARAM_NOT_TYPE_ERROR",
        label=lookup_key,
        expected="non-zero integer",
        value=value,
        problem=f"Parameter '{param_name}' must be an int, got '{type(value).__name__}'.",
        how_to_fix=(
            config["fix"],
            f"Example: {config['example']}",
        ),
        exception=TypeError
    )
```

Both kinds live one per file in a `_validations/` folder next to the logic that uses them (or
`_init_validators/`, in rules). The name reads as a sentence: *raise a duplicate-parameter error*, *validate that
the parameter is an integer*. This validator builds its card inside, and the next part says when that is the
rule.

## When a validation is one file, and when two

The only difference between a `raise_…` and a `validate_…` is the condition: one raises at once, the other
checks first. Three cases follow from that.

**One condition, one error: one file.** `logic/check_library/_validations/validate_library_folder_exists.py`
checks one thing and builds its card itself. A `raise_check_folder_missing_error.py` beside it would be called
from this one line and from nowhere else:

```python
from pathlib import Path
# Outers
from ....exceptions import GuideError


def validate_library_folder_exists(
    folder: Path,
) -> None:
    """Check that the folder to check exists.

    Args:
        folder: The folder of the library.

    Raises:
        GuideError: If the path does not exist or is not a folder.
    """

    # 1. A path that is not a folder cannot be checked
    if not folder.is_dir():
        raise GuideError(
            error_name="GUIDE_CHECK_FOLDER_MISSING_ERROR",
            what="The folder to check does not exist or is not a folder.",
            value=str(folder),
            expected="the folder of a library, `simplibs-<name>`",
            how_to_fix=(
                "Give the path of the folder of the library: `simplibs-guide check <folder>`.",
                "Or run the command inside that folder, without an argument.",
            ),
        )
```

**No condition: a raiser.** When the caller decides when to raise, the error is written once in a `raise_…`
(the example in [A `raise_…` function](#a-raise_-function): `add_param` and flat mode both raise it).

**Several branches: a raiser that thins the validation.** `validate_ignore_rules` has six conditions that all
end in the same card with another `problem`. Without a raiser, six copies of the card would bury the
conditions; with one, each condition is one line, and the raiser holds the card once. The raiser is used by
this validation only, so its file has an underscore, and so has the function in it: a file is named after what it
defines (2.5):

```python
from collections.abc import Collection
# Inners
from ._raise_check_ignore_invalid_error import _raise_check_ignore_invalid_error


def validate_ignore_rules(
    value: object,
    known_checks: Collection[str],
) -> None:
    """Check that the rules of `[tool.simplibs-guide.check]` are written as expected."""

    # 1. The rules are an array of tables
    if not isinstance(value, list):
        _raise_check_ignore_invalid_error("`ignore` must be an array of tables", value)

    for rule in value:
        # 2. Each rule is a table with a `path`, a `reason` and, if needed, `checks`, and nothing else
        if not isinstance(rule, dict):
            _raise_check_ignore_invalid_error("a rule must be a table with a `path` and a `reason`", rule)
        …
```

*Why:* a file pays for itself by what it removes from the code. A raiser that serves one condition removes
nothing, and the reader has to open a second file to see what the first one says. A raiser that serves six
conditions removes six cards.

## The fast path

For code where speed matters, the check is a **chain of plain conditions**. The `validate_*` calls below it run
only when the chain failed, so they always end in an exception and their time does not count.
`rules/predicates/arithmetic/HasRemainder.py`:

```python
    def __init__(self, divisor: int, remainder: int) -> None:

        # 1. Parameter validation
        if not (
            is_integer(divisor)
            and divisor != 0
            and is_integer(remainder)
            and 0 <= remainder < abs(divisor)
        ):
            validate_param_is_integer("HasRemainder", "divisor", divisor)
            validate_param_is_not_zero("HasRemainder", "divisor", divisor)
            validate_param_is_integer("HasRemainder", "remainder", remainder)
            validate_param_remainder_in_range("HasRemainder", divisor, remainder)

        # 2. Parameter assignment
        self.divisor = divisor
        self.remainder = remainder
```

Two habits keep it readable: the calls under the condition follow the order of the conditions, and every
condition has its `validate_*` that says what exactly was wrong.

## `@validate_call` and `_validate_call=False`

For anything more complex the decorator checks the arguments by their annotations. It costs a little, which is
negligible next to a complex calculation, and the code stays free of validation noise. A function under it
takes the reserved keyword `_validate_call`; a trusted internal caller passes `False` so that data already
checked is not checked twice:

```python
    @validate_call(materialize_iterators=True)
    def add_params(
        self,
        params: Iterable[inspect.Parameter],
        *,
        _validate_call: bool = True
    ) -> None:
        """Add several parameters, one after another.

        Args:
            params: The parameters to add, in the order they are given.
            _validate_call: Reserved switch of `@validate_call`. False skips the
                validation of the arguments; trusted internal callers pass it.

        Raises:
            ParamError: As `add_param`.
        """
        for param in params:
            self.add_param(param, _validate_call=False)
```

The same line stands in every docstring that has the parameter: *Reserved switch of `@validate_call`. False
skips the validation of the arguments; trusted internal callers pass it.* Options of the decorator, such as
`materialize_iterators=True` (a one-shot iterator such as a generator is read once into a tuple, instead of
being rejected), go into its parentheses.

## The error card

An error of `simplibs-exception` is a card that describes what happened, passes the data and advises how to
fix it. Only filled fields are printed, so one `message` is enough for a plain error; in the author's own code
the fullest sensible form is the norm.

| Field | What it holds |
| :--- | :--- |
| `error_name` | The name of the error in the banner (see below). |
| `label` | What was checked: a parameter, an attribute, `Rule.param`. |
| `value` | The value that failed. `None` counts as a value; "not given" is a separate sentinel. |
| `expected` | What was expected, in a few words. |
| `problem` | What is wrong. A string, or a tuple for several lines. |
| `how_to_fix` | Steps that help, one per line, shown as a checklist. |
| `exception` | A class to add to the parents, or a caught error (see below). |
| `message`, `context` | A free-text line, and extra data (ids, paths) when they help. |

The card, fully filled, looks like this:

```
═════════════════════════════════════════════════════════════════
⚠️ ERROR NAME: label
═════════════════════════════════════════════════════════════════
Message:   ...
Expected:  ...
Got:       ... (type)
Problem:   ...
Context:   ...
File info: ... | line: ... | function: ...
File path: ...
─────────────────────────────────────────────────────────────────
🔧 How to fix:
     • ...
═════════════════════════════════════════════════════════════════
Intercepted exception (type):
    ...
```

## Which exception

Every library after `exception` raises through it, so general errors are shared instead of defined again in
every library. A library defines its own class only for a failure that fits none of these.

| What went wrong | Exception |
| :--- | :--- |
| An argument or a value is not acceptable | `ParamError` (under `ValidationError`) |
| An object is not in the state the operation needs | `StateError`, `InitializationError`, `ConfigurationError` |
| A resource is missing, exists already, or cannot be reached | `NotFoundError`, `AlreadyExistsError`, `AccessError` |
| A running operation failed | `OperationError` |
| A value cannot be converted | `ConversionError` |
| A dependency is missing or incompatible | `DependencyError` |

`ParamError` is by far the most used.

## `exception=`: a class or a caught error

* **A class** (`exception=ValueError`) is added to the parents of the raised error, so `except ValueError`
  still catches it. In the libraries the targets are mostly `ValueError` (56 uses) and `TypeError` (32).
* **A caught error** (`exception=e`) gives its class to the parents, and its text is printed at the bottom of
  the card, so `from e` is not needed.

*Trade-off, accepted:* since the errors come from `exception`, a single library cannot be caught on its own;
everything is caught as `SimpleException` or by its category. If it is ever needed, the library defines
`class SomeError(ValueError): ...` and passes it as `exception=`.

## `error_name`

Usually `UPPER_SNAKE_CASE`, such as `PARAM_NOT_TYPE_ERROR`. The name is a code, not a sentence: it is exported
unchanged in `to_dict()` and `to_json()`, it goes into the `key=value` line of the `LOG` mode as one token, and
it is easy to find with a search. If a reader prefers spaces, the display may show `_` as a space.

A name carries the prefix of its library (`UPPER` of [chapter 2 of the structure guide](../../structure/README_GUIDE_STRUCTURE.md#2-names-one-name-three-shapes), or a shorter one that the library chooses once), then the domain of the code that raises it, then what happened, and ends with `_ERROR`: `GUIDE_NAMES_INVALID_NAME_ERROR`. Keyword arguments of the call
have no spaces around `=` (`error_name="..."`), as in PEP 8.

*When not:* a name that has to match an outside code (a standard, a status) may keep the form of that code.

[🔼 Back to Top](#-guide-code--validation-and-exceptions-in-detail)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

