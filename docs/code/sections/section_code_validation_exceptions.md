# 🛡️ Guide: Code — validation and exceptions in detail

Detail for [chapter 7 of the code guide](../README_GUIDE_CODE.md#7-validation-and-exceptions). The chapter gives
the rules; this page shows each piece in a real file and lists the fields and categories of the error card.

---

## 🧭 Table of Contents

* [A `raise_…` function](#a-raise_-function)
* [A `validate_…` function](#a-validate_-function)
* [Where the condition stands](#where-the-condition-stands)
* [The fast path](#the-fast-path)
* [`@validate_call` and `_validate_call=False`](#validate_call-and-_validate_callfalse)
* [The error card](#the-error-card)
* [Which exception](#which-exception)
* [`exception=`: a class or a caught error](#exception-a-class-or-a-caught-error)
* [Two traps worth knowing](#two-traps-worth-knowing)
* [`error_name`](#error_name)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

---

## A `raise_…` function

It has no condition. It builds the message and raises. It is a file of its own, and the caller shows the condition above it (see
[below](#where-the-condition-stands)). `signature/collector/_methods/_validations/
raise_duplicate_parameter_error.py`:

```python
import inspect
from typing import NoReturn
from simplibs.exception import ParamError
# Outers
from ....exceptions import SimplibsSignatureError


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
        ParamError: Always (also catchable as `SimplibsSignatureError` and
            `ValueError`).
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
        error_name="SIGNATURE_COLLECTOR_DUPLICATE_PARAMETER_ERROR",
        label="param.name",
        value=param.name,
        expected="a unique parameter name",
        problem=problem,
        how_to_fix=(
            f"Ensure that the parameter name '{param.name}' is unique within the signature.",
            "If you intend to overwrite existing parameters, set 'accept_double=True' in the collector.",
            "Check if you are accidentally adding the same source or function multiple times.",
        ),
        exception=(SimplibsSignatureError, ValueError),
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
`exception=(SimplibsSignatureError, ValueError)` puts both into the MRO, so `except ValueError` still works.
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
the parameter is an integer*. This validator is shared by many callers and builds its card inside; the next part
says where the condition stands in other cases.

## Where the condition stands

The only difference between a `raise_…` and a `validate_…` is the condition: one raises at once, the other
checks first. What follows is a **recommendation**, not a rule. The idea behind it: *code reads best when the
condition is on view in the caller, so that nothing has to be opened to see what is checked, and the card of the
error (a dozen lines) is kept out of the way.*

**One condition, one error: the condition in the caller, the card in a `raise_…`.** A real pair of this library: in
`pack_and_unpack_batches/_helpers/plan_batch/split_batch.py` the condition stands in the code and the raiser holds the card:

```python
    # 1. Without a marker there is no file; a text of another kind must not pass quietly
    matches = list(MARKER_PATTERN.finditer(text))
    if not matches:
        raise_batch_empty_error()
```

and `_validations/raise_batch_empty_error.py` holds nothing but the card:

```python
def raise_batch_empty_error() -> NoReturn:
    """Raise the error for a text with no marker line.

    Raises:
        GuideError: Always.
    """

    # 1. Raise the error with the way out; nothing of the batch has been written yet
    raise GuideError(
        error_name="GUIDE_BATCH_EMPTY_ERROR",
        what="The batch has no marker line, so it holds no file.",
        expected="at least one line `# >>> relative/path`",
        how_to_fix=(
            "Start every file of the batch with a line `# >>> relative/path` and put its content under it.",
            "Check that the right file was given and that it is not empty.",
        ),
    )
```

The reader sees *what* is checked and *what happens*; the card with its `how_to_fix` lives in the file named after
the error.

**Several conditions: one chain in the caller, and `validate_…` under it.** The conditions are written one after
another as a single condition (the fast path, below). When everything holds, nothing else runs; when anything
fails, the `validate_…` calls under the chain follow, each with **one** of the conditions (the same one as in the
chain), and the first that finds the fault raises its card. The condition therefore lives twice, on purpose: in
the chain, for the reader of the caller, and inside each `validate_…`, which says what exactly was wrong. A
`validate_…` is here not to save files but to let several conditions be written as one. When a condition changes,
it changes in both places; otherwise a failed chain could fall through without an error.

**A `validate_…` may also stand alone**, as code is usually written: a validator that many callers share
(`validate_param_is_integer`), a single check that is called once (`validate_library_folder_exists`), or one that calls several checks one after another and is itself called always (for
example `validate_instance` in a stepper). Its name is true, because it really validates, and splitting it into a
chain and separate validators would make the code harder to read, not easier. The criterion is the same as
everywhere: the code that describes itself better wins.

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

*Why:* a raiser takes the card out of the code and leaves the condition on view; a `validate_…` lets several
conditions be written as one chain. Neither is there to count files.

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
condition has its `validate_*` that says what exactly was wrong. Each `validate_*` holds **one** of the conditions
of the chain, so the condition is written twice, and both places change together. A condition of the chain must **never raise by itself** (`start <= end` for a naive and an aware date, `math.isfinite(10**400)`); where it could, the guard goes into the `validate_…` and the chain is not used.

**Everything is checked before the work (fail fast).** When a run builds a result from many parts (every element type needs a randomizer), the whole check comes first, as a shared validation, so that no half result is made. A shared validation takes the name of the calling function as a parameter (`type_name`), because a card that names one function would be wrong for the other callers.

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

| Field | Type | What it holds |
| :--- | :--- | :--- |
| `error_name` | `str` | The name of the error in the banner (see below). |
| `label` | `str` | What was checked: a parameter, an attribute, `Rule.param`. |
| `value` | any | The value that failed. `None` counts as a value; "not given" is a separate sentinel. |
| `expected` | `str` | What was expected, in a few words. |
| `problem` | `str`, or a tuple of `str` | What is wrong. |
| `how_to_fix` | `str`, or a tuple of `str` | Steps that help, one per line, shown as a checklist. |
| `exception` | class, caught error, or a tuple of them | What to add to the parents, or the caught error (see below). |
| `message` | `str` | A free-text line; one is enough for a plain error. |
| `context` | `str`, or a tuple of `str` | Extra data (ids, paths) when it helps. |

**A string is one line, a tuple is several.** In the `PRETTY` mode the items of a tuple stand under each other,
aligned; in `ONELINE` and `LOG` they are joined by a space. So a tuple is a tool for a line break, not a way to
write a long text: a long one-line text is written as a string, split in the source by implicit concatenation
inside parentheses (no comma). **A one-element tuple (`problem=("text",)`) is written as a plain string**: the
library flattens it, so it works, but it only adds noise. A tuple of two or more items is right where the
lines are meant to stay apart (`how_to_fix` is the usual case).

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
  still catches it. In the libraries the targets are mostly `ValueError` (56 uses) and `TypeError` (32). A class
  that a protocol demands works the same way (`exception=KeyError` for `__getitem__`): the card is a `KeyError`,
  and its text is not wrapped in quotes, because the card prints itself.
* **A caught error** (`exception=e`, taken from `except X as e`) gives its class to the parents, becomes the
  `__cause__`, and its text is printed at the bottom of the card, so `from e` is not needed. An instance belongs
  only to a caught error; where there is none, a class is passed.
* **A tuple** of classes (and errors) adds all of them. This is the way for a library to give its errors a mark of
  its own: a class `class SomeError(ValueError): ...` is passed once (or set as the default of a subclass), and it
  is merged with what the call passes; a class that is already a parent of another one in the list is dropped.

A native exception stays in the code only where a framework needs exactly that class and nothing else (for example
`AssertionError` in a test helper), and the notes of the file say why.

**The mark of a library.** Errors that come from `exception` look alike whichever library raised them. Where that
matters, a library can define `class Simplibs<Name>Error(Exception)` with nothing but a docstring, or take over the
mark of the library it extends, and pass it first in the tuple of its cards. A library that needs neither has none ([7.6 of the code guide](../README_GUIDE_CODE.md#76-which-exception)). The class does not inherit from a
builtin: each card names its own.

```python
# Outers
from ...exceptions import SimplibsSignatureError

        exception=(SimplibsSignatureError, ValueError),
```

A tuple like this needs `simplibs-exception>=1.2.0`; older versions fail with a metaclass conflict.

**The same mark for the decorators.** A refusal by `@validate_call` or `@validate_dataclass` is made by another library,
so the mark is handed to the decorator. A class or a tuple of classes works:

```python
@validate_call(exception=SimplibsSignatureError)
def add_param(param: inspect.Parameter) -> None: ...
```

| What fails                                                | Carries the mark |
|:----------------------------------------------------------|:-----------------|
| the type of an argument, or of the result (`check_return`) | yes             |
| a rule given in `overrides`, also when it raises itself   | yes              |
| a missing or extra argument (`TypeError` of Python)       | no               |
| an error raised in the body of the function               | no               |
| a wrong use of the decorator, found when it is applied    | no               |

The decorators take `exception=` from `simplibs-validate` 1.2.0.

## Two traps worth knowing

Neither is a rule for every function; both are easy to miss, because tests with a list and a plain call pass.

**A one-shot iterator that is read twice.** A generator that was read once is empty the second time, and the result is
wrong without any error. It concerns code that reads its input more than once: a retry, two branches over the same
data, a check before the work. Two ways out are good:

* **read it once into a `tuple`** (`@validate_call(materialize_iterators=True)`), when the data is finite and fits
  into memory;
* **refuse it with an error**, when it may be endless or very large, so that the caller decides.

**`StopIteration` out of a thread.** It cannot be put into a future: when a function run by `asyncio.to_thread` lets
it out (a `next()` over an empty iterator is enough), the `await` never ends. Code that runs functions of others in a
thread catches it **inside the thread** and raises an error of its own, with the original as the cause.

[▲ Back to top](#-table-of-contents)

---

## `error_name`

Usually `UPPER_SNAKE_CASE`, such as `PARAM_NOT_TYPE_ERROR`. The name is a code, not a sentence: it is exported
unchanged in `to_dict()` and `to_json()`, it goes into the `key=value` line of the `LOG` mode as one token, and
it is easy to find with a search. If a reader prefers spaces, the display may show `_` as a space.

Readability decides how long the name is, and whether the library or the domain stands in front
([7.7 of the code guide](../README_GUIDE_CODE.md#77-error_name)). Keyword arguments of the call have no spaces
around `=` (`error_name="..."`), as in PEP 8.

*A shared validation* (one validator that serves many parameters, such as "is not an `int`") may keep **one code
for the category**, and the `label` says which parameter failed. A code per parameter would only multiply names
that carry the same fault. In the table of the README such raisers may share one row.

*When not:* a name that has to match an outside code (a standard, a status) may keep the form of that code.

[🔼 Back to Top](#️-guide-code--validation-and-exceptions-in-detail)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

