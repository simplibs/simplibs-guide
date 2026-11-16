# 🧪 Guide: Tests

Status: ✅ written from `simplibs-style` (1214 tests, 100 % line and branch coverage, run on the author's machine).
🟡 Provisional: [Testing tools of other simplibs libraries](#testing-tools-of-other-simplibs-libraries) (to be filled from the libraries themselves) and the [mutation check](#verifying-the-tests) (done by hand so far).

How the tests of a simplibs library are laid out, what they must cover for each kind of code, and
how they are verified. The rules are the ones the `simplibs-style` tests follow; the snippets are
taken from them. The setup around the tests (`pyproject.toml`, CI matrix) is in
[README_GUIDE_PROJECT](README_GUIDE_PROJECT.md).

---

## 🧭 Table of Contents

* [The layout of `tests/`](#the-layout-of-tests)
* [What gets a test file](#what-gets-a-test-file)
* [The principles](#the-principles)
* [Tables: how a test is written](#tables-how-a-test-is-written)
* [Testing errors](#testing-errors)
* [What to cover, per kind of code](#what-to-cover-per-kind-of-code)
* [Environment and global state](#environment-and-global-state)
* [Threads, async tasks and context variables](#threads-async-tasks-and-context-variables)
* [Definition folders: summary tests](#definition-folders-summary-tests)
* [The public API test](#the-public-api-test)
* [Verifying the tests](#verifying-the-tests)
* [How tests are handed over](#how-tests-are-handed-over)
* [Testing tools of other simplibs libraries](#testing-tools-of-other-simplibs-libraries)
* [Checklist before the tests are done](#checklist-before-the-tests-are-done)
* [Gotchas found in practice](#gotchas-found-in-practice)
* [Open questions](#open-questions)

[⬅️ Back to the guide](README_GUIDE.md)

---

## The layout of `tests/`

The tests **mirror `src/simplibs/<name>/`**, folder for folder.

```
tests/
├── conftest.py                        ◄── restores global state after every test; shared fixtures
├── test_public_api.py                 ◄── the root's `__all__`
├── base_class/
│   ├── test_StyleDefiner.py
│   ├── _helpers/
│   │   ├── test_apply_style.py
│   │   ├── patterns/test_CODE_PATTERN.py
│   │   └── validations/test_raise_code_not_text_error.py
│   └── _validations/…
├── presets/
│   ├── test_attributes.py             ◄── a summary test for a whole definition folder
│   └── …
└── settings/
    ├── _helpers/test__is_dumb_terminal.py
    └── test_get_styles_enabled.py
```

Rules:

* **A code file `x.py` is tested by `test_x.py`** in the same relative folder. Leading underscores
  and letter case are kept: `_is_dumb_terminal.py` → `test__is_dumb_terminal.py`,
  `CODE_PATTERN.py` → `test_CODE_PATTERN.py`. The mirror lets you find a missing test by comparing
  two trees.
* **No `__init__.py` in `tests/`.** It works because every test file is named after a code file,
  so the names are unique. pytest's default import mode needs unique file names; if a collision ever
  appears, add `--import-mode=importlib` to `addopts` rather than adding `__init__.py` files.
* **`conftest.py` lives in the root of `tests/`.** Template: [`templates/conftest.template.py`](../templates/conftest.template.py).

---

## What gets a test file

* **Every code file** that holds logic or a value: constants, patterns, helpers, classes, public
  functions.
* **Validation raisers** (`raise_*_error.py`) get their own tests with the tooling of
  `simplibs-exception` (see [Testing tools](#testing-tools-of-other-simplibs-libraries)). The code
  that calls a raiser does **not** repeat the raiser's checks: it asserts only that the right
  error comes out ([Testing errors](#testing-errors)).
* **Definition-only folders** (a folder of one-line presets) get one summary test per folder, not
  one file per definition ([below](#definition-folders-summary-tests)).
* **`__init__.py` files** are not tested one by one; what they export is covered by
  [the public API test](#the-public-api-test).

---

## The principles

1. **Expected values are written by hand, as literals.** If a test builds its expectation from the
   code under test, a wrong value in the code is repeated in the test and cancels out. Write
   `"\033[91m"`, not `ESCAPE_PREFIX + ANSI.FG_BRIGHT_RED + ESCAPE_SUFFIX`.
2. **A test checks one behavior and its name says which.** Names are sentences:
   `test_refuses_everything_that_is_not_a_bool`, `test_a_decorated_function_can_call_itself`.
3. **Many cases of one behavior go into a table; different behaviors go into different tests.**
4. **A test does not depend on the machine.** Environment variables, whether the output is a
   terminal and every global switch are set by the test and restored after it
   ([Environment and global state](#environment-and-global-state)).
5. **Test the contract, not the implementation.** Private attributes are read only when the file
   under test *is* the private unit.
6. **Documented surprises are pinned down.** If a design note says "`"0"` counts as set" or "a
   trailing reset is followed by the sequence", a test says it too, so a change is a decision.
7. **A test must be able to fail.** Coverage shows that a line ran, not that anything was checked
   ([Verifying the tests](#verifying-the-tests)).
8. Test functions are annotated (`-> None`, typed parameters). Comment banners
   (`# ----…` plus a title) divide a long file into themes.

[▲ Back to top](#-table-of-contents)

---

## Tables: how a test is written

Tables stand at the top of the file, in uppercase, grouped by reason with comments. One table can
drive several tests.

```python
ACCEPTED = [
    # The bare form
    ("91", "91"),
    # With the trailing "m"
    ("91m", "91"),
    # The full escape sequence
    ("\033[91m", "91"),
]

REFUSED = [
    # (input, error name, the built-in error the ParamError also is)
    (91, "STYLE_CODE_NOT_TEXT", TypeError),
    ("", "STYLE_EMPTY_CODE", ValueError),
]


@pytest.mark.parametrize("code, expected", ACCEPTED)
def test_reduces_every_spelling_to_the_bare_code(code: str, expected: str) -> None:
    assert normalize_code(code) == expected


@pytest.mark.parametrize("code, expected", ACCEPTED)
def test_normalizing_twice_changes_nothing(code: str, expected: str) -> None:
    once = normalize_code(code)

    assert normalize_code(once) == once
```

* **Two tables, accepted and refused**, is the default shape for anything that validates.
* **Stacked `parametrize`** gives a cross product: `global_value × override` is four cases from
  two lines.
* **`pytest.param(..., id="…")`** names the cases of a decision matrix, so a failure reads as
  `force-color-beats-dumb` and not as a tuple (see `test_should_enable_styles_by_default.py`).
* **The tables are the specification.** A reader who reads only them knows what is accepted and
  what is not.

---

## Testing errors

Every error of a simplibs library is a `ParamError` from `simplibs-exception`. A test asserts
three things, and not the message text:

```python
with pytest.raises(ParamError) as caught:
    normalize_code(91)

assert caught.value.error_name == "STYLE_CODE_NOT_TEXT"     # which card
assert isinstance(caught.value, TypeError)                  # which built-in it also is
assert caught.value.label == "n"                            # only when the label carries information
```

* **`error_name`** pins the card; the message can be reworded freely.
* **The wrapped built-in** (`TypeError`, `ValueError`) is part of the contract: users catch it.
* **`label`** is asserted where it says *which* argument failed (`r`, `g`, `b`, `n`), not where it
  is a constant.
* **A refusal changes nothing.** After a refused call, assert that the state is as it was
  (`test_a_refused_value_leaves_the_switch_where_it_was`).
* **When two arguments are wrong, say which is reported first only if the code documents it.**
  Otherwise the order is an implementation detail and a test would freeze it.

[▲ Back to top](#-table-of-contents)

---

## What to cover, per kind of code

When a new code file arrives, find its kind below and start from that list.

| Kind of code | Cases that belong in its test |
|---|---|
| **Constant** | The exact value; the type; its framing or length; the relation to its siblings. A family (`FG_BLACK … FG_WHITE`) is checked by index (`30 + i`) as well as by a hand-written table. |
| **Regular-expression pattern** | Use `fullmatch`. A list of valid inputs with the captured groups; a list of invalid ones: empty, only separators, a doubled or dangling separator, surrounding space, a trailing newline, a partial match, **non-ASCII digits** (`"٣"`, fullwidth `"１"`). If it is used with `search` or `sub`, a test inside a longer text and one that must *not* match inside a longer sequence. |
| **Strict function** (validator, parser) | Both sides of every boundary (`-1, 0, 255, 256`); wrong types including `None`; **`True`/`False` where a number or a `bool` is required**; a float with a whole value (`255.0`); a number written as text; containers. A function that "never raises" gets hostile inputs and an `is None` check. |
| **Normalizer** | Every accepted spelling; the result's exact type (`type(x) is str`); **idempotence** (normalizing the result changes nothing). |
| **Immutable value class** | Read-only properties raise `AttributeError`; no `__dict__` when `__slots__` is used; equality, hash agreeing with equality, use in a `set` and as a dict key; `repr` (and `eval(repr(x)) == x` when it looks like a constructor call); operators return `NotImplemented` and raise `TypeError` on **both** sides (`a + x`, `x + a`); `sum([...])` when `__radd__` supports it. |
| **Builder function** | The result equals the style written by hand; foreground and background differ; keyword-only parameters refuse a positional value (`TypeError`); every argument is validated and named in the error. |
| **Global switch / settings** | The priority matrix, one case per combination; reading the environment again on every call; the scoped override wins over the global value but does not move it. |
| **Context manager that is also a decorator** | The state inside the block and after it; after an exception; the exception is not swallowed; nesting; one instance reused in a row and inside itself; a decorated function calling itself; the `as` target; a misuse guard such as `__bool__` raising `ParamError`. |
| **Re-exports** | Identity with `is`, not equality: the root hands out the very objects of the sub-package. |

[▲ Back to top](#-table-of-contents)

---

## Environment and global state

Under pytest the output is captured, so `sys.stdout` is **not a terminal** and a library that asks
the terminal gets a different answer than in a shell. CI machines (Linux, Windows, macOS) differ
again. So a test that depends on the environment sets it.

Template: [`templates/conftest.template.py`](../templates/conftest.template.py). From `simplibs-style`:

```python
ENVIRONMENT_NAMES = ("NO_COLOR", "FORCE_COLOR", "TERM")


@pytest.fixture(autouse=True)
def restore_global_styles_switch():
    """Give every test the process-wide switch as it found it."""
    saved = GLOBAL_STYLES_SWITCH.enabled
    yield
    GLOBAL_STYLES_SWITCH.enabled = saved


@pytest.fixture
def clean_environment(monkeypatch):
    """Remove every variable that influences the default; the test sets only what it needs."""
    for name in ENVIRONMENT_NAMES:
        monkeypatch.delenv(name, raising=False)
```

Rules:

* **State is restored by an autouse fixture**, so no test has to remember to. The test *moves the
  attribute* (`SWITCH.enabled = …`); it never rebinds the name, because other modules hold the
  original object.
* **`clean_environment` is opt-in.** A test that reads the environment asks for it, then sets the
  variables it needs with `monkeypatch.setenv`. Never assign to `os.environ` directly:
  `monkeypatch` puts the real environment back.
* **`monkeypatch.setattr(sys, "stdout", fake)`** replaces the output. A fake is a tiny class in the
  test file (`FakeStream(is_terminal)` with `isatty()`); also test the odd streams: `None`, a
  closed stream, an object without `isatty`, an `isatty` that raises.
* **A test that needs a known state sets it** (`set_styles_enabled(True)`); it never relies on the
  default.
* **Import-time behavior** (a constant computed from the environment when the module loads) is tested
  by executing the module once more, without registering it:

  ```python
  spec = importlib.util.find_spec(MODULE_NAME)
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)
  ```

  `importlib.reload` would put a new object into the module while the rest of the library keeps
  the old one; a fresh copy leaves the library untouched.

---

## Threads, async tasks and context variables

A context variable gives every thread and every async task its own value. The tests prove it with
real threads and tasks; no plugin is needed.

```python
def test_an_override_in_one_thread_is_invisible_to_the_others() -> None:
    inside, release = threading.Event(), threading.Event()

    def work() -> None:
        with StylesOverride(True):
            inside.set()
            release.wait(timeout=5)

    thread = threading.Thread(target=work)
    thread.start()
    try:
        assert inside.wait(timeout=5)
        assert STYLES_OVERRIDE.get() is None            # the main thread sees nothing
    finally:
        release.set()
        thread.join(timeout=5)
```

* **Every wait has a timeout** and the thread is released in `finally`, so a failing test fails
  instead of hanging the whole run.
* **Assert only what is guaranteed:** a value set in one thread does not appear in another. Do
  not assert that a new thread starts with the value of its parent.
* **Async:** run the coroutines with `asyncio.run(...)` inside a plain test. Two tasks started by
  `asyncio.gather`, the first inside the override and both yielding with `await asyncio.sleep(0)`,
  show that each task has its own context.

[▲ Back to top](#-table-of-contents)

---

## Definition folders: summary tests

A folder in which every file is one line (`RED = StyleDefiner(ANSI.FG_RED)`) would give 62 files
with one or two `assert`s each. A **summary test per folder** is better: one hand-written table of
the folder, and it can check what a test of a single file cannot.

**Use a summary test when** every file is a plain definition with no branches and no more than
two behaviors. **Keep one test per file** when a file has logic.

The file is `tests/<package>/test_<folder>.py` (for example `tests/presets/test_standard_colors.py`);
no empty sub-folders are kept for it. It checks:

| Check | Why a per-file test cannot do it |
|---|---|
| **The folder holds exactly the expected files**, and **exports exactly the expected names** | A preset added without a table row, or forgotten in `__init__.py`, fails at once. This replaces the comfort of "every file has its test file". |
| **Every file defines the object the folder exports** | A copy-paste slip in one file is found. |
| **Every name is the same object in the package and in the root** | The re-export chain is intact. |
| **No two definitions write the same value** | A duplicated code is found. |
| **The values** (a hand-written table) and **what they produce** | The definition itself. |
| **The relations**: `RED_BOLD == RED + BOLD`, `WARNING == BRIGHT_YELLOW_BOLD` | These span several files. |

The two helpers every such file starts with:

```python
def exported_styles() -> dict[str, StyleDefiner]:
    return {n: v for n, v in vars(folder).items() if isinstance(v, StyleDefiner)}


def module_names() -> set[str]:
    return {module.name for module in pkgutil.iter_modules(folder.__path__)}
```

To reach the *file* behind a name, use `sys.modules[f"{folder.__name__}.{name}"]`: after
`from .RED import RED` the package attribute `RED` is the style, not the module.

---

## The public API test

`tests/test_public_api.py` guards the one place a user meets the library. The names are written
out by hand, in groups, and checked:

* `__all__` lists exactly the expected names, with no duplicates;
* every listed name can be read from the root, and **no public name is missing from `__all__`**
  (the public non-module names of the root equal `__all__`);
* `from <package> import *` brings exactly `__all__`;
* every name is of the right kind (class, function, style instance);
* every name is **the same object** as in its sub-package (`is`);
* the sub-package lists everything its folders define;
* a few lines as a user writes them (`(RED + BOLD)("x", use_style=True)`), and the `py.typed`
  marker is next to the package.

A new public name is added to the list in this test; the failing test is the reminder.

---

## Verifying the tests

Three layers, each answers a different question.

1. **Do they run, and what do they reach?**
   ```bash
   pytest --cov=simplibs.<name> --cov-branch --cov-report=term-missing -q
   ```
   For code of the kind described here the target is 100 % of lines **and** branches. A missing
   line is either a missing test or dead code; decide which.
2. **Can they fail?** *(mutation check by hand; 🟡 not automated yet)* Copy the library, break
   it in a few places and confirm that tests fail. Typical mutations: change a constant, drop a
   branch, swap the order of two arguments, delete a restore, drop an `isinstance(…, bool)` guard.
   In `simplibs-style` each round of hand-made mutations (about fifteen in all) made tests fail. It is
   cheap and should be repeated for every new file group; coverage cannot tell you this.
3. **Do they run everywhere?** The CI matrix of [README_GUIDE_PROJECT](README_GUIDE_PROJECT.md)
   (three systems, three Python versions).

**When an AI writes the tests**, it can run them only with what its sandbox has. It may have no
network, no `pytest` and no `simplibs-exception`; then it uses stand-ins and says so. The author's
run on the real machine is the real verification: report the summary line and the coverage table.

---

## How tests are handed over

* **In batches ordered by dependency:** constants and patterns → settings → helpers → the class →
  builders → definition folders → public API. A failure then points at the lowest layer.
* **Each batch is one text file** in which every test file starts with a marker line
  `# >>> tests/<path>`; a small script splits it into the real structure (the author's tool). Several
  small batches may arrive in one reply.
* **Each batch comes with the list of every file it adds** and the observations made while writing
  (a surprising behavior that a test now pins down).
* **The author runs the whole suite** and answers with the result.

---

## Testing tools of other simplibs libraries

🟡 *To be filled from the libraries themselves.* Some libraries ship their own test helpers so
that tests of their users stay short.

| Library | Tool | What it is for | Described in |
|---|---|---|---|
| `simplibs-exception` | `simplibs.exception.testing`, e.g. `assert_exception_class(MyError)` | Audits exception classes (inheritance and MRO, defaults, constructors, serialization) and runs matrix-driven checks of validation functions and error payloads. | its `README_TESTING.md` |

For every further library add the row, and a short section: when to reach for the tool, one
example of a test written with it, and what it replaces from [the principles](#the-principles).
The tests of the validation raisers in `simplibs-style` (`…/validations/test_raise_*.py`) are
the working examples for the first row.

---

## Checklist before the tests are done

- [ ] The test tree mirrors the code tree; every code file has its test file or is covered by a
      summary test.
- [ ] Every expected value is a hand-written literal.
- [ ] Every validating function has an accepted table and a refused table; every refusal asserts
      `error_name` and the wrapped built-in.
- [ ] Strict `bool` parameters are tested with `True`, `False`, `1`, `0`, a string and `None`.
- [ ] No test depends on the real environment, the terminal or the order of the tests.
- [ ] Global state is restored by a fixture; tests that need a known state set it.
- [ ] Threads and tasks have timeouts and a `finally`.
- [ ] The public API test lists every name of `__all__`.
- [ ] Coverage of lines and branches is 100 %; the missing parts, if any, were decided.
- [ ] A mutation check was done for the new files.
- [ ] The whole suite ran on the author's machine.

---

## Gotchas found in practice

| What happened / what to know | What to do |
|---|---|
| `"_DESIGN_NOTES".isupper()` is `True`, so a scan for "uppercase names" picks up the private notes constant. | Also exclude names that start with `_`. |
| `True` and `False` are integers. A check `isinstance(x, int)` accepts them. | Test `True`/`False` for every numeric parameter and `1`/`0` for every `bool` parameter. |
| `\d` in a pattern accepts non-ASCII digits (Arabic-Indic, fullwidth). | Put `"٣"` and `"１"` into the refused table of every digit pattern. |
| `match` or `search` accepts surrounding text; `$` accepts a trailing newline. | Test patterns with `fullmatch` and include `"1\n"`. |
| After `from .RED import RED` the package attribute `RED` is the object, not the module. | Reach the module through `sys.modules`. |
| `isatty()` of a closed stream raises `ValueError`; a windowed program has `sys.stdout = None`. | Fake both. |
| Under pytest the output is not a terminal; the "default" of a terminal-aware switch is `False`. | Set the state the test needs. |
| `importlib.reload` of a module that holds a global object creates a second object. | Execute a fresh copy of the module without registering it. |
| A thread test without timeouts hangs the whole run when it fails. | `wait(timeout=…)`, `join(timeout=…)`, release in `finally`. |

---

## Open questions

Things seen but **not yet decided**; mark them when they are:

* **Testing the validation raisers.** The author wrote them with `simplibs-exception` tooling; the
  pattern is to be described here from those tests.
* **Mutation testing as a tool.** Done by hand so far; whether a tool is worth adding is open.
* **A coverage floor in CI** (`--cov-fail-under=100`): not decided.
* **A shared test-support module** for the fakes (`FakeStream`) that repeat in several files.
* **Tests of the `tools` kind** (functions, decorators outside a class) are not covered by this
  guide; none were written in `simplibs-style`.

[▲ Back to top](#-table-of-contents)
