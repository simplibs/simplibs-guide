# 🧩 Guide: Code — classes in detail

Detail for [chapter 6 of the code guide](../README_GUIDE_CODE.md#6-classes). The chapter gives the rules; this
page shows a whole class from a real library and explains how its parts fit.

---

## 🧭 Table of Contents

* [A whole class: `ParameterCollector`](#a-whole-class-parametercollector)
* [Its `_methods/` folder](#its-_methods-folder)
* [Another shape: a `Rule` class](#another-shape-a-rule-class)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

---

## A whole class: `ParameterCollector`

`signature/collector/ParameterCollector.py`, with its notes. It gathers parameters from many sources into one
valid, ordered set.

```python
import inspect
from typing import Iterable
from simplibs.validate import validate_call
# Outers
from .._commons import names_to_tuple
# Inners
from ._methods import add_param as _add_param
from ._constants import (
    BINDING_NAMES,
    WITHOUT_DEFAULT,
    CONTAIN_DEFAULT,
    POSITIONAL_ONLY,
    POSITIONAL_OR_KEYWORD,
    VAR_POSITIONAL,
    KEYWORD_ONLY,
    VAR_KEYWORD,
)


class ParameterCollector:
    """Collect parameters from any number of sources into one valid, ordered set.

    It applies the exclusion rules, settles name collisions, keeps the order that
    Python requires and, in flat mode, turns everything into one keyword-only API.
    Feed it with `add_param` / `add_params`, read the result with
    `get_ordered_params`.
    """

    # --- Attributes Type Annotations ---
    _excluded_names: set[str]
    _seen_names: dict[str, tuple[inspect._ParameterKind, str]]
    _accept_double: bool
    _replace_double: bool
    _include_variadic: bool
    _flat_to_kwargs: bool
    _params_map: dict[inspect._ParameterKind, dict[str, list[inspect.Parameter]]]

    @validate_call(materialize_iterators=True)
    def __init__(
        self,
        *,
        excluded_names: str | Iterable[str] = (),
        accept_double: bool = True,
        replace_double: bool = True,
        include_variadic: bool = True,
        include_binding: bool = True,
        flat_to_kwargs: bool = False,
        _validate_call: bool = True
    ) -> None:
        """Create a collector with its exclusion, collision and mode rules.

        Args:
            excluded_names: Names to leave out (list, set, tuple or generator);
                a single string is one name.
            accept_double: If False, a name collision raises `ParamError`. If True,
                `replace_double` decides who wins.
            replace_double: True: the later parameter replaces the earlier one.
                False: the earlier one stays. In flat mode the later one is kept as
                well, renamed to `name_1`, `name_2`, ...
            include_variadic: If False, every `*args` and `**kwargs` is left out,
                whatever it is called.
            include_binding: If False, parameters named `self` and `cls` are left out.
            flat_to_kwargs: If True, every parameter becomes keyword-only; `*args`
                is dropped and all `**kwargs` merge into one.
            _validate_call: Reserved switch of `@validate_call`. False skips the
                validation of the arguments; trusted internal callers pass it.
        """

        # 1. Build excluded names set (variadics are excluded by kind, not by name)
        self._excluded_names = set(names_to_tuple(excluded_names))
        if not include_binding:
            self._excluded_names.update(BINDING_NAMES)

        # 2. Store configuration
        self._include_variadic = include_variadic
        self._accept_double = accept_double
        self._replace_double = replace_double
        self._flat_to_kwargs = flat_to_kwargs

        # 3. Initialize name tracking (maps name to its location for O(1) replacement)
        self._seen_names = {}

        # 4. Initialize tiered storage map using constants
        self._params_map = {
            kind: {WITHOUT_DEFAULT: [], CONTAIN_DEFAULT: []}
            for kind in (
                POSITIONAL_ONLY,
                POSITIONAL_OR_KEYWORD,
                VAR_POSITIONAL,
                KEYWORD_ONLY,
                VAR_KEYWORD
            )
        }

    @validate_call
    def add_param(
        self,
        param: inspect.Parameter,
        *,
        _validate_call: bool = True
    ) -> None:
        """Add one parameter, subject to the exclusion, collision and order rules.

        Args:
            param: The parameter to add.
            _validate_call: Reserved switch of `@validate_call`. False skips the
                validation of the arguments; trusted internal callers pass it.

        Raises:
            ParamError: On a refused collision (`accept_double=False`), a positional
                parameter that breaks Python's order rule, or an unsupported kind.
                The collector is unchanged after such an error.
        """
        _add_param(
            param=param,
            excluded_names=self._excluded_names,
            include_variadic=self._include_variadic,
            flat_to_kwargs=self._flat_to_kwargs,
            accept_double=self._accept_double,
            replace_double=self._replace_double,
            seen_names=self._seen_names,
            params_map=self._params_map,
        )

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

    def get_ordered_params(
        self
    ) -> tuple[inspect.Parameter, ...]:
        """Return the stored parameters in the order Python requires.

        Returns:
            A tuple ordered by kind (positional-only, ordinary, `*args`, keyword-only,
            `**kwargs`). Inside the two positional kinds, required parameters come
            before optional ones; keyword-only parameters keep the order they
            were added in.
        """
        return tuple(
            param
            for category_map in self._params_map.values()
            for param_list in category_map.values()
            for param in param_list
        )


_DESIGN_NOTES = """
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
| `_seen_names`       | Name -> (kind, tier). Collision lookup and removal.               |
| `_params_map`       | Kind -> tier -> list. The storage.                                |

## Tiered Storage
Each kind has two lists, `WITHOUT_DEFAULT` and `CONTAIN_DEFAULT`, and
`get_ordered_params` reads them in the order Python requires: positional-only,
ordinary, `*args`, keyword-only, `**kwargs`; required before optional inside the
two positional kinds. Keyword-only parameters have a single tier and keep the
order they arrived in. Because the order comes from the storage, sources can be
loaded in any order; only a positional parameter that Python's order rule cannot
accept is refused.

## Behaviour Lives in Plain Functions
`add_param` (and its private parts) is a function in `_methods`; the class only
holds the state and passes it in. The rules can then be tested without
building a collector.

## What It Refuses
A collision when `accept_double=False`, a positional parameter that breaks the
order rule (a required one after an optional one, or an optional positional-only
one in front of a required ordinary one), and a kind the storage has no slot
for. It does not look at annotations or default values. A refusal never leaves
a trace: the collector is as it was before the call.

## Replacement
A later parameter of the same kind and tier replaces an earlier one on the spot
and keeps its position; see `add_param`.

## Excluded Names
A lone string is one name (`names_to_tuple`), not a collection of letters.

## `include_variadic` and `include_binding`
Different mechanisms on purpose. Variadics have a kind of their own and are
excluded by it, so `*a` and `**options` go as well as `*args`. `self` and `cls`
are ordinary parameters recognised only by convention, so they are excluded by
name.

## Where an Error Points
Every error here is a `ParamError`; see the notes of the package root.
"""
```

What to see in it:

* **The class holds state and the interface.** The constructor and the two small public methods
  (`add_params` is a loop, `get_ordered_params` is one expression) stay in the class.
* **`add_param` is thin.** It only passes the state (`self._excluded_names`, `self._params_map`, ...) to the
  function `_add_param`, which holds the rules. The rules can be tested without building a collector.
* **No `__slots__` here.** The attributes are declared by annotations under
  `# --- Attributes Type Annotations ---`. Both forms exist (6.5).
* **`_validate_call: bool = True`** in the public methods, and `add_params` calling
  `self.add_param(param, _validate_call=False)`: validate once at the entrance, not twice (7.3).
* **The notes** carry a table of the state and a section called *Behaviour Lives in Plain Functions*,
  which says why the class is built this way.

## Its `_methods/` folder

```
collector/
├── ParameterCollector.py              ◄── state, constructor, thin methods
├── __init__.py
├── _constants/                        ◄── parameter kinds, storage tiers, names (internal)
└── _methods/
    ├── __init__.py                    ◄── exports only add_param
    ├── add_param.py                   ◄── the entry function of the method
    ├── _find_colliding_names.py       ◄── its private parts
    ├── _find_free_name.py
    ├── _flat_params_to_kwargs.py
    ├── _positional_empty_order_check.py
    ├── _remove_param.py
    ├── _replace_param.py
    └── _validations/                  ◄── the errors of the collector
        ├── raise_duplicate_parameter_error.py
        ├── raise_invalid_parameter_kind_error.py
        └── raise_invalid_parameter_order_error.py
```

The function behind the method takes the state as arguments, and it changes the two containers in place:

```python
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
```

Its folder says in the notes what is public and what is a private part:

```python
_DESIGN_NOTES = """
# Collector Methods Sub-Package

## Purpose
The logic of `ParameterCollector` as plain functions: state goes in as
arguments, so each function can be tested without building a collector. Plain
imports, no `__all__`: the package root decides what is public.

## Internal Components Registry

| Component                       | Type        | Description                                              |
| :------------------------------ | :---------- | :------------------------------------------------------- |
| `add_param`                     | Function    | The single entry door: exclude, collide, order, store.   |
| `_find_colliding_namess`         | Function    | Which stored parameters a new one collides with.         |
| `_find_free_name`               | Function    | The first free `name`, `name_1`, `name_2`, ...           |
| `_flat_params_to_kwargs`        | Function    | Flat mode: everything keyword-only.                      |
| `_positional_empty_order_check` | Function    | The positional order rule Python enforces.               |
| `_remove_param`                 | Function    | Removes a stored parameter and forgets its name.         |
| `_replace_param`                | Function    | Stores a parameter in the place of another.              |
| `_validations`                  | Sub-package | The errors of the collector.                             |

Only `add_param` is exported; the underscored functions are its private parts.
"""
```

*Why a leading underscore inside `_methods/`?* The folder `_methods/` is internal, but only `add_param`
is the door, and the same rule that makes `_methods/` and `_validations/` underscore folders (2.5) applies to
the files. The underscore on `_find_colliding_names.py` (and on the function inside it) marks the parts
that nobody outside this folder calls.

## Another shape: a `Rule` class

A rule class is small and has no `_methods/`: its logic is one expression. Here the visual banners that
divide a class into areas are used (they are optional, 6.6):

```python
from typing import Any
from simplibs.exception import ValidationError
# Outers
from ...base_class import Rule
from ..numeric.IsInteger import is_integer
from .._init_validators import (
    validate_param_is_integer,
    validate_param_is_not_zero,
    validate_param_remainder_in_range,
)


class HasRemainder(Rule):
    """Value must give the specified remainder when divided by divisor.

    Rule:
        value % divisor == remainder

    Example:
        validate(value, HasRemainder(divisor=3, remainder=1))
    """

    __slots__ = ("divisor", "remainder")

    # ----------------------------------------------------------------------
    # Constructor initialization
    # ----------------------------------------------------------------------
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

    # ----------------------------------------------------------------------
    # Rule definition
    # ----------------------------------------------------------------------
    def is_valid(self, value: Any) -> bool:

        # 1. Evaluate whether the value is an int and matches the required remainder
        return (

            # 1.1 Check that the value is of type int (excluding bool)
            isinstance(value, int)
            and not isinstance(value, bool)

            # 1.2 Check that it matches the required remainder
            and value % self.divisor == self.remainder
        )

    # ----------------------------------------------------------------------
    # Description definition
    # ----------------------------------------------------------------------
    def describe(self) -> str:

        # 1. Phrase built from the rule's parameters
        return f"remainder {self.remainder} when divided by {self.divisor}"

    # ----------------------------------------------------------------------
    # Exception definition
    # ----------------------------------------------------------------------
    def build_exception(
        self,
        value: Any,
        value_name: str | None = None,
        context: str | None = None,
    ) -> Exception:

        # 1. Prepare data
        # 1.1 When value is not a number
        if not is_integer(value):
            problem = f"Value {value!r} of type '{type(value).__name__}' is not an integer."
            how_to_fix = "Provide an integer value."
            exception_type = TypeError

        # 1.2 When the value does not have the required remainder
        else:
            actual_remainder = value % self.divisor
            problem = (
                f"Value {value!r} has remainder {actual_remainder} "
                f"when divided by {self.divisor}, but expected {self.remainder}."
            )
            how_to_fix = (
                f"Provide an integer 'n' where n % {self.divisor} == {self.remainder} "
                f"(e.g., {self.remainder}, {self.remainder + abs(self.divisor)})."
            )
            exception_type = ValueError

        # 2. Build the exception
        return ValidationError(
            error_name="HAS_REMAINDER_ERROR",
            label=value_name,
            expected=f"remainder {self.remainder} when divided by {self.divisor}",
            value=value,
            problem=problem,
            context=context,
            how_to_fix=how_to_fix,
            exception=exception_type,
        )
```

* `__slots__` lists the attributes, and the subclass declares its own.
* The **constructor** validates on the fast path (7.2): a chain of conditions, with the `validate_*` calls
  under it that run only when the chain failed.
* **`is_valid`** is one expression, and it is still numbered (`1.1`, `1.2` mark the two checks inside).

[🔼 Back to Top](#-guide-code--classes-in-detail)

[⬅️ Back to the guide](../README_GUIDE_CODE.md)

