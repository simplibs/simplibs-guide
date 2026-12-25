# 🧪 Guide: Testing raisers and refusing functions with `assert_exception_function`

Status: ✅ settled.

`assert_exception_function` is the most used testing tool in the system. Every library has validation raisers
(`raise_*_error`) and public functions that refuse bad input, and this one call tests both. This document is the
whole guide to it: the shape of a raiser test, the rules, what the comparison really does, and the traps.

Parameters are **not** repeated here; the single source for them is the
[README of the tool](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/README_TESTING.md)
in `simplibs-exception` (its `orchestrators/README_FUNCTION.md`).

---

## 🧭 Table of Contents

* [What one call does](#what-one-call-does)
* [The shape of a raiser test](#the-shape-of-a-raiser-test)
* [The rules](#the-rules)
* [Arguments: tuple, `Kwargs`, wrapper](#arguments-tuple-kwargs-wrapper)
* [What the comparison really does](#what-the-comparison-really-does)
* [What goes into the table of cases](#what-goes-into-the-table-of-cases)
* [Functions that refuse](#functions-that-refuse)
* [Reading a failure](#reading-a-failure)
* [Checklist for a raiser test](#checklist-for-a-raiser-test)
* [Open questions](#open-questions)

[⬅️ Back to README_GUIDE_TESTS](README_GUIDE_TESTS.md)

---

## What one call does

One call runs four steps in a fixed order, and the first failing step stops the rest:

| Step | Subtest name | What is checked | When |
|---|---|---|---|
| 1 | `test_callable` | the target is callable | always |
| 2 | *(inside `valid_params`)* | `valid_params` pass **without** raising | only if `valid_params` is given |
| 3 | `test_raises_exception`, `test_exception_type` | `invalid_params` raise, and the exception is an instance of `exception_type` | always |
| 4 | `test_<field>` | every field you pass (`error_name`, `label`, `value`, `problem`, `expected`, `how_to_fix`, `exception`, …) | only fields not left out, and only with `deep_check=True` (the default) |

It **returns the caught exception**, so you can keep asserting on it.

If step 3 catches the wrong class, the call fails at once with a `[Framework Guard]` message; the usual reason is a
`TypeError` from a wrong number of arguments, so check `invalid_params` first.

[▲ Back to top](#-table-of-contents)

---

## The shape of a raiser test

A `validate_…` that builds its own error card (code guide 7.4) is tested the same way: its
rows are the values that make the condition fail, and `valid_params` covers the quiet return.

The golden shape, one file per raiser ([README_GUIDE_TESTS](README_GUIDE_TESTS.md), C5). Taken from
`simplibs-extractor` with the docstring removed (C1):

```python
import pytest
from simplibs.exception import ParamError
from simplibs.exception.testing import assert_exception_function
from simplibs.extractor.definitions._validations import raise_profile_output_name_error


@pytest.mark.parametrize("value", ["x/y.md", "", "a\\b.md", None], ids=["slash", "empty", "backslash", "none"])
def test_raise_profile_output_name_error_contract(subtests, value) -> None:
    expected = "a portable file name (no path separators or forbidden characters)"

    exc = assert_exception_function(
        subtests,
        raise_profile_output_name_error,
        invalid_params=(value,),
        exception_type=ParamError,
        error_name="EXTRACTOR_PROFILE_INVALID",
        label="profile output_name",
        value=value,
        problem=f"The output name {value!r} is not a usable file name.",
        expected=expected,
        how_to_fix=f"Provide {expected}.",
        exception=ValueError,
        verbose=False,
    )

    # Catchable as the wrapped standard type
    assert isinstance(exc, ValueError)
```

Read it top to bottom: *which* class, *which* name, *what* the card says, *what* it wraps, and that a caller can
catch it as the standard type.

[▲ Back to top](#-table-of-contents)

---

## The rules

| # | Rule | Why |
|---|---|---|
| R1 | **One parametrized test function per raiser** (or per `validate_…` with its error inside), named `test_<raiser>_contract`, in `_validations/test_<raiser>.py`. A second function only for a separate branch (for example the default of an optional argument). A raiser shared by several callers has a row for each of them. | A raiser has one contract; the cases are rows in a table, not copies of a test. |
| R2 | **Pin the whole card**: `exception_type`, `error_name`, `label`, `value`, `problem`, `expected`, `how_to_fix` and `exception`, whatever the raiser sets. Leave a field out only when the raiser leaves it unset. | The card is the user-facing contract; a field you do not pin can change silently. |
| R3 | **Texts are literals copied from the raiser.** A part that depends on the case is built from the case's own input (`f"... {value!r} ..."`), never from the raiser's code. | If the test builds its expectation from the code, a wrong text is repeated and cancels out (principle 1). |
| R4 | Pass **`verbose=False`** ([C3](README_GUIDE_TESTS.md#the-conventions)). | One line per test; the first failure is enough. |
| R5 | **Keep the returned exception** and assert it is catchable as the standard type it wraps (`assert isinstance(exc, ValueError)`). Do **not** also assert `SimpleError`; `exception_type` already implies it. The mark of a library (`Simplibs<Name>Error`) **is** asserted with `isinstance`: catching it is the whole purpose of the class. A raiser that chains (`raise … from error`) also asserts `__cause__`. | `exception=` only compares the field; `isinstance` proves a caller really can `except ValueError`. |
| R6 | **Arguments go straight into `invalid_params`**, keyword arguments through `Kwargs`. A local wrapper function only to bind arguments that are the same in every row. | A wrapper that just forwards its arguments adds code and hides the call ([below](#arguments-tuple-kwargs-wrapper)). |
| R7 | **Paste the whole text of the card from the raiser** and drop only the parts you cannot know (a value that changes per call). The default substring comparison is used; `exact_match=True` is not. | A text pasted whole must fit as a whole, so it is as strict as equality for everything the test claims to know; the default keeps the freedom to check only a prefix (`startswith=True`) or to cut a variable part without building helpers. |
| R8 | Never `deep_check=False` in a raiser test, and no `intro=`. Fields `message`, `context`, `get_location`, `oneline` only when the raiser sets them. | `deep_check=False` skips the card, which is the whole point. |

[▲ Back to top](#-table-of-contents)

---

## Arguments: tuple, `Kwargs`, wrapper

`invalid_params` and `valid_params` are normalized by one rule, and it is strict on purpose:

| You write | The function is called as |
|---|---|
| `("bad",)` | `func("bad")` |
| `(path, root)` | `func(path, root)` |
| `(("a", "b"),)` | `func(("a", "b"))`, one tuple argument |
| `Kwargs(strict=True)` | `func(strict=True)` |
| `(path, Kwargs(exception=ValueError))` | `func(path, exception=ValueError)`, a **trailing** `Kwargs` becomes the keyword arguments |

A plain `dict` is **never** expanded into keyword arguments, so a dictionary can be tested as an ordinary value.
Anything that is not a `tuple` or `Kwargs` fails with a `[Framework Guard]` message that shows the right forms.

**More than one argument needs no wrapper.** `invalid_params=(step, result)` is enough (see
`test_raise_step_result_error` in `simplibs-extractor`). About half of the existing raiser tests define a local
`raising_wrapper` that only forwards its arguments; R6 removes it. Reach for a wrapper only to **bind** values that
are identical in every row, so the table stays about the cases:

```python
def raising_wrapper(rejected):
    raise_rule_param_invalid_error("SizeIs", "rule", rejected, "a Rule instance")

assert_exception_function(
    subtests, raising_wrapper, invalid_params=("bad",), ...
)
```

[▲ Back to top](#-table-of-contents)

---

## What the comparison really does

The string fields (`error_name`, `label`, `message`, `expected`, `problem`, `context`, `how_to_fix`) are normalized
and compared in **one of three modes**, the same for all of them:

| Mode | Switch | Passes when |
|---|---|---|
| substring (default) | none | the expected text is **contained** in the actual text |
| prefix | `startswith=True` | the actual text **starts with** the expected text |
| equality | `exact_match=True` | the two texts are **equal** |

Normalization: a `tuple` is joined with a space, `None` and `UNSET` become `""`, anything else goes through `str()`.
Consequences that matter when you write a test:

| Trap | What happens | What to do |
|---|---|---|
| **Substring accepts extra text** | A card that gained a sentence still passes a test holding the old text; a partial `error_name` passes a longer one. | Paste the whole text again whenever the raiser changes (R7); when a test must prove equality or absence, use `exact_match=True` in that one call. |
| **`None` and `""` check nothing in the default mode** | `label=None` normalizes to `""`, and `""` is contained in every text, so the check always passes. | To assert "no label", use `exact_match=True`. |
| **A tuple equals its joined text** | `problem=("a", "b")` and `problem="a b"` are the same to the comparison. | It is safer not to rely on the tuple-versus-string shape being checked. |
| **`exact_match` is all or nothing** | It applies to every string field of the call; you cannot mix modes per field. | Pass each pinned field in full; fields you leave out are skipped. |
| **`value` and `exception` are not text** | `value` is compared with `==` (NaN-safe: two NaNs are equal); `exception` with `==`, so `exception=ValueError` compares classes. | Pass the real object, not a string form of it. |
| **`skip_locations` is a prefix check** | The real value is a superset (class, global and system blacklists are merged in). | Pass only your own entries. |
| **Left out ≠ `None`** | A field you do not pass is not checked at all; `None` is a check (see above). | Pass `None` only on purpose. |

[▲ Back to top](#-table-of-contents)

---

## What goes into the table of cases

The rows of the table are the **shapes of the rejected value that change what the card says or which branch runs**,
not many values of the same shape.

* **Every branch of the raiser** gets at least one row. A raiser with `if kind is X … else …` is two rows, each with
  its own expected texts.
* **The awkward values**: `None`, an empty string or collection, a `bool` where an `int` is expected, a subclass,
  an instance where a class is expected.
* **Rows of one table share the check that sits under them.** If two rows need different expected texts that cannot be
  written as one formula over the input, they are two tests ([R1](#the-rules)).
* **Use `ids=`** whenever the values do not read well in the report (`ids=["slash", "empty", "none"]`).
* **Several independent dimensions** stack as several `@pytest.mark.parametrize` decorators and give the full grid
  (a step kind × a returned type in `test_raise_step_result_error`).
* **What the card prints from the input** (a type name, a count, a `repr`) is built in the test from the same input:
  `problem=f"The step returned {type(result).__name__}, not str."`.

[▲ Back to top](#-table-of-contents)

---

## Functions that refuse

The same tool tests a **public function that refuses bad input**, not only a raiser. It adds one useful thing
there: `valid_params` proves, in the same call, that the happy path does not raise.

```python
def test_unknown_key_gives_a_not_found_card_listing_the_registered_keys(subtests) -> None:
    PROFILE_REGISTRY.clear()
    register_profile(Profile("b", "x"))
    register_profile(Profile("a", "y"))
    register_profile(GENERIC_ALL)

    assert_exception_function(
        subtests,
        get_profile,
        invalid_params=("python/missing",),
        valid_params=("a/y",),
        exception_type=NotFoundError,
        error_name="EXTRACTOR_PROFILE_NOT_FOUND",
        label="profile 'python/missing'",
        value="python/missing",
        problem="No profile is registered under 'python/missing'.",
        expected="One of the registered profiles: a/y, b/x, generic/all.",
        exception=LookupError,
        verbose=False,
    )
```

Which tool for which refusal:

| Situation | Use |
|---|---|
| The function builds the card itself, or the card depends on state (the registry above) | `assert_exception_function` with the fields that carry that information |
| The function only passes a bad value to a raiser, **one** representative case | `assert_exception_function` with `exception_type`, `error_name`, `valid_params` (R2 is for the raiser's own test) |
| A **long table** of bad values for the same refusal | `pytest.raises(<class>)` in a parametrized test, plus `error_name` ([C4](README_GUIDE_TESTS.md#the-conventions)) |

State that a card prints (a registry, a counter, an environment variable) is **set up by the test and restored by
`conftest.py`** ([principle 4](README_GUIDE_TESTS.md#the-principles)), never left to whatever ran before.

[▲ Back to top](#-table-of-contents)

---

## Reading a failure

With `verbose=False` the first failing check raises and the report shows that one assertion. To see **all** failing
fields at once, flip `verbose=True` for a moment: each step becomes its own subtest, named as in
[the table at the top](#what-one-call-does), and the report lists the ones that failed. Switch it back before you commit (C3).

| Report says | Look at |
|---|---|
| `[Framework Guard] Invalid parameter container type` | `invalid_params` is not a `tuple` or `Kwargs`; usually `("x")` instead of `("x",)` |
| `[Framework Guard] … unexpected exception type` | a `TypeError` from the call itself: wrong number of arguments; or the function raises a different class |
| `test_raises_exception` fails | the function did **not** raise for this input; the row is wrong or the code is |
| `test_<field>` fails | that one field of the card; the assertion shows expected versus actual |

[▲ Back to top](#-table-of-contents)

---

## Checklist for a raiser test

- [ ] The file is `tests/.../_validations/test_<raiser>.py` (the same for a `validate_…` with its error inside), one parametrized `test_<raiser>_contract`.
- [ ] Every branch of the raiser has a row; `None`, empty and awkward values are in.
- [ ] `exception_type`, `error_name`, `label`, `value`, `problem`, `expected`, `how_to_fix`, `exception` are all pinned.
- [ ] The texts are copied literals; only input-dependent parts are formulas over the row.
- [ ] `verbose=False`; no `deep_check=False`; no `intro`.
- [ ] The returned exception is checked with `isinstance(exc, <wrapped type>)`.
- [ ] Arguments are passed straight in; a wrapper exists only if it binds constants.
- [ ] No test asserts a message text through `message=` unless the raiser sets one.

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **A raiser with several branches**: one test function per branch (three files do it today) or one function with a
  table that carries the expected texts as columns. Decided case by case until a clear winner shows up.
* **Whether the old tests that use a forwarding wrapper** are rewritten when their library is next touched.

[▲ Back to top](#-table-of-contents)
