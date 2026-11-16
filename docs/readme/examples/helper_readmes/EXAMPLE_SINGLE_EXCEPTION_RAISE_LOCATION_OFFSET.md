<!-- An example WRITTEN FOR THIS GUIDE: the content comes from README_RAISE_LOCATION_OFFSET.md of simplibs-exception,
     the arrangement follows README_HELPER_SINGLE.md.tmpl. The code was copied from that README; the examples were not executed. -->

# 🧩 `exception/tools/raise_location_offset`

**A decorator that makes an error point at the caller instead of at the helper.**

A helper that checks its arguments raises from inside itself, so the traceback ends at the helper's own
`raise` line — a place the person calling it never wrote. `raise_location_offset` catches what the helper
raises and raises it again, so that the report points to the line that **called** the helper.

```python
from simplibs.exception import SimpleException
from simplibs.exception.tools import raise_location_offset

@raise_location_offset(offset=1)
def assert_positive_number(n: int):
    if n <= 0:
        raise SimpleException(value=n, label="number", expected="a value strictly greater than 0")

assert_positive_number(-10)      # the traceback points at this line, not into the helper
```

## A note on what it does *not* touch

Only an `Exception` is caught. `KeyboardInterrupt`, `SystemExit` and the other exceptions that are not
`Exception` pass through unchanged — an interrupt must never be re-raised from a wrapper.

---

## 🧭 Table of Contents

* [`raise_location_offset`](#raise_location_offset)
* [Why it is built this way](#why-it-is-built-this-way)
* [Under the hood](#under-the-hood)
* [Practical usage](#practical-usage)
* [Errors of this decorator](#errors-of-this-decorator)

[⬅️ Back to main README](../../README.md#-tools--small-helpers-for-errors)

---

### `raise_location_offset`

Decorates a function so that every exception it raises is re-raised with its reported location moved
out of the function, to the caller.

**Parameters:**

* `offset` (*int*, default `1`): The relative stack-frame offset applied to the exception's reported
  location. `1` points to the caller of the decorated function.

**Returns:**

* `Callable[[Callable[..., Any]], Callable[..., Any]]`: A decorator. The decorated function keeps its
  name, signature, docstring and annotations (`functools.wraps`).

**Raises:**

* Nothing of its own. An exception that has a `with_location_offset` method (a `SimpleException`) is
  raised again **with the offset applied**; any other `Exception` (`ValueError`, `KeyError`, …) is raised
  again unchanged.

**Example usage:**

```python
@raise_location_offset()                 # the default offset: 1
def check(n): ...

@raise_location_offset(offset=2)         # one more frame out, for a helper called by a helper
def check_deep(n): ...

check_deep.__name__                      # -> 'check_deep'   (the wrapper keeps the metadata)
```

[▲ Back to top](#-table-of-contents)

---

### Why it is built this way

* **The validation stays clean.** The decorator is a wrapper around the function, so the code that
  validates does not also have to know about stack frames.
* **The metadata is kept.** `functools.wraps` leaves the name, the docstring and the annotations as they
  were, so editors and type checkers still see the real function.
* **No import of a concrete exception class.** The decorator asks the caught exception whether it has
  `with_location_offset` (duck typing). That keeps the package free of import loops, and any exception
  that offers the method takes part.
* **`raise … from None`.** For both kinds of exception the re-raise hides the wrapper's own frame, so the
  traceback shows the original error and nothing added by the decorator.

[▲ Back to top](#-table-of-contents)

---

### Under the hood

```python
def raise_location_offset(
    offset: int = 1
) -> Callable[[Callable[..., Any]], Callable[..., Any]]:

    # 1. The decorator receives the function
    def decorator(func: Callable[..., Any]) -> Callable[..., Any]:

        # 2. The wrapper keeps the signature and the metadata of the function
        @functools.wraps(func)
        def wrapper(*args: Any, **kwargs: Any) -> Any:

            # 2.1 Run the function inside a guard
            try:
                return func(*args, **kwargs)
            except Exception as e:

                # 2.2 An exception that can shift its location gets the offset
                if hasattr(e, "with_location_offset"):
                    raise e.with_location_offset(offset) from None

                # 2.3 Any other exception is raised again unchanged
                raise e from None

        return wrapper

    return decorator
```

> 💡 To shift the location of **one** exception inside an `except` block, and not of a whole function,
> the sibling tool `raise_with_location_offset` does the same in a single call.

[▲ Back to top](#-table-of-contents)

---

### Practical usage

**Without the decorator** — the report points into the helper:

```python
def assert_positive_number(n: int):
    if n <= 0:
        raise SimpleException(value=n, label="number", expected="a value strictly greater than 0")

assert_positive_number(-10)      # 💥 the traceback points at "raise SimpleException" inside the helper
```

**With the decorator** — the report points to the call:

```python
@raise_location_offset(offset=1)
def assert_positive_number(n: int):
    if n <= 0:
        raise SimpleException(value=n, label="number", expected="a value strictly greater than 0")

assert_positive_number(-10)      # 🎉 the traceback points at this line
```

[▲ Back to top](#-table-of-contents)

---

### Errors of this decorator

It raises **no cards of its own**: whatever the decorated function raises is what the caller receives,
with the location moved when the exception supports it.

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../README.md#-tools--small-helpers-for-errors)
