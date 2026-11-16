## Testing validation raisers

A raiser (`raise_*_error.py`) has no logic. It receives the rejected value and raises one `ParamError`
card. Its test therefore checks **the whole card**, once, and nothing else. The code that *calls* the
raiser only checks the card's name ([Testing errors](#testing-errors)), so the card text is pinned in
one place.

The raiser, from `simplibs-style`:

```python
def raise_use_style_not_bool_error(value: Any) -> NoReturn:
    raise ParamError(
        error_name="STYLE_USE_STYLE_NOT_BOOL",
        label="use_style",
        value=value,
        problem="Only True, False or None can decide whether this call is styled.",
        expected="True, False, or None to follow the current setting.",
        how_to_fix=(
            "Pass True to force styling, or False to force plain text.",
            "Leave `use_style` out to follow the current setting.",
        ),
        exception=TypeError,
    )
```

Its test, with the tool `assert_exception_function` of `simplibs-exception`:

```python
@pytest.mark.parametrize("value", ["no", "yes", "", 1, 0, 3.14, [], ["x"], {"a": 1}])
def test_raise_use_style_not_bool_error_contract(subtests, value) -> None:
    """Verify raise_use_style_not_bool_error produces a well-formed ParamError card."""

    assert_exception_function(
        subtests,
        raise_use_style_not_bool_error,
        invalid_params=(value,),                  # the positional arguments of the call
        exception_type=ParamError,
        error_name="STYLE_USE_STYLE_NOT_BOOL",
        label="use_style",
        expected="True, False, or None to follow the current setting.",
        value=value,                              # the card must carry the rejected value
        problem="Only True, False or None can decide whether this call is styled.",
        how_to_fix=(
            "Pass True to force styling, or False to force plain text.",
            "Leave `use_style` out to follow the current setting.",
        ),
        exception=TypeError,                      # the built-in the card wraps
        verbose=False,
    )
```

**What the call does**, in this order: it checks that the target is callable; if `valid_params` is
given, that the function accepts them; it calls the function with `invalid_params` and checks that the
raised exception is an instance of `exception_type`; then it checks every card field that was passed.
It returns the caught exception for further asserts.

Rules:

* **One file per raiser**, in the mirrored place
  (`tests/base_class/_validations/test_raise_use_style_not_bool_error.py`), one `parametrize` table
  and one test function. All twelve raisers of `simplibs-style` are tested this way.
* **The table holds rejected values of every kind**, because a raiser builds the card from whatever it
  is given: the test shows that the card carries the value also when it is `""`, `[]` or `{"a": 1}`.
  *Which* values are rejected is decided by the caller and tested there.
* **The card fields are literals copied from the raiser.** A reworded card makes the test fail; that
  is intended, the text of the card is the raiser's contract.
* **`exception=` is the built-in the card wraps** (`TypeError`, `ValueError`), the one users catch.
* **Fields that carry nothing are left out** (`context`, `get_location`): `UNSET`, the default, means
  "do not check".
* **`valid_params` is omitted for a raiser**, which has no happy path. A *validator* that accepts some
  values passes them: `valid_params=({},)`, so a function that rejects everything is not mistaken for
  a correct one.
* **`verbose=False` in routine runs;** `verbose=True` shows every check as its own subtest when a
  test fails.
* **Text fields are compared by substring by default** (`in`), `value` by `==`. Pass `exact_match=True`
  when the exact text is the contract. *Not tried in `simplibs-style` yet; try it on one raiser with a
  tuple `how_to_fix` before switching all of them.*

**Two shapes.** The mirrored layout (one file per raiser) is the default. `simplibs-exception` also
tests a whole subsystem in one test: `exceptions_bulk_test(subtests, ITEMS)`, where `ITEMS` mixes
exception classes, plain tuples `(ExceptionClass, function, *params)` and `FuncCase(...)` objects for the
cases that need field checks. Which shape the mirror rule allows is [still open](#open-questions).

A library with exception classes of its own adds one `assert_exception_class(subtests, MyError)` test
per class. `simplibs-style` has none: every error is a `ParamError`.

[▲ Back to top](#-table-of-contents)

---

