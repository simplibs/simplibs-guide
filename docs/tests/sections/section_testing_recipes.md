# 🧪 Recipes: what to cover, per kind of code

Status: 🟡 **in use**. Written from the suites of `text`, `path`, `file`, `extractor`, `regex`, `types`, `validate` and `logger`, and from the pilots on `extractor-css` and `extractor-html`.

The plain-`pytest` half of the guide: how a table is written, how a refusal is asserted, what belongs in the test of each
**kind of code**, and the tests that stand **beside** a testing-tool call. When a kind has a tool, the tool comes first
([the table in README_GUIDE_TESTS](../README_GUIDE_TESTS.md#what-is-under-test-what-tests-it)); the recipe says what else the kind needs.

---

## 🧭 Table of Contents

* [Tables: how a test is written](#tables-how-a-test-is-written)
* [Testing errors in calling code](#testing-errors-in-calling-code)
* [What to cover, per kind of code](#what-to-cover-per-kind-of-code)
* [Beside the tool: the tests that go next to a contract](#beside-the-tool-the-tests-that-go-next-to-a-contract)
* [Warnings](#warnings)
* [Offsets and spans](#offsets-and-spans)
* [Environment and global state](#environment-and-global-state)
* [Platforms and the file system](#platforms-and-the-file-system)
* [Threads, async tasks and context variables](#threads-async-tasks-and-context-variables)
* [Definition folders: summary tests](#definition-folders-summary-tests)
* [Summary tests](#summary-tests)
* [Tests of the testing tools themselves](#tests-of-the-testing-tools-themselves)
* [Verifying the tests](#verifying-the-tests)
* [Gotchas found in practice](#gotchas-found-in-practice)
* [Open questions](#open-questions)

[⬅️ Back to README_GUIDE_TESTS](../README_GUIDE_TESTS.md)

---

## Tables: how a test is written

Tables stand at the top of the file, in uppercase, grouped by reason with comments. One table can drive several tests.
From `simplibs-regex` (docstrings dropped, C1):

```python
CASES = [
    (LOWERCASE_LETTER, "[a-z]", ["a", "z"], ["A", "5", "é", "ab"]),
    (UPPERCASE_LETTER, "[A-Z]", ["A", "Z"], ["a", "5", "É"]),
    (HEX_DIGIT, "[0-9a-fA-F]", ["0", "9", "a", "F"], ["g", "G", "-", "٣"]),
]


@pytest.mark.parametrize(("node", "expected", "matches", "non_matches"), CASES)
def test_character_class_presets(subtests: Any, node, expected, matches, non_matches) -> None:
    assert_pattern(subtests, node, expected, matches=matches, non_matches=non_matches, verbose=False)
```

* **Two tables, accepted and refused**, is the default shape for anything that validates.
* **Stacked `parametrize`** gives a cross product: two lines make a grid.
* **`ids=`** names the cases whenever the values do not read well in the report (`ids=["START", "END"]`); `pytest.param(..., id="…")`
  does the same for a single row of a decision matrix, so a failure reads `force-color-beats-dumb` and not a tuple.
* **A table of lambdas keyed by a readable label** is the shape for "many ways to call it wrong": the key is the
  test id, the lambda is the call ([the argument sweep](#summary-tests)).
* **The tables are the specification.** A reader who reads only them knows what is accepted and what is not.

[▲ Back to top](#-table-of-contents)

---

## Testing errors in calling code

Every error of a simplibs library is a `ParamError` (or another class of `simplibs-exception`; `ParamError` is a subtype of `ValidationError`). Before a test of a new check is written, a real run shows which class is raised and how a composed description reads (`Annotated[int, rule]` is reported as `AllOf`); neither is guessed. Code that **calls** a raiser asserts
the class and the card's `error_name`, never the message text ([C4](../README_GUIDE_TESTS.md#the-conventions)):

```python
with pytest.raises(ParamError) as caught:
    normalize_code(91)

assert caught.value.error_name == "STYLE_CODE_NOT_TEXT"     # which card
assert isinstance(caught.value, TypeError)                  # the built-in it also is, only where users rely on it
```

**The mark is worth a test of behaviour.** A library with a mark (`Simplibs<Name>Error`) checks that a refused input
can really be caught by it. Full coverage does not show a forgotten `exception=`: the line runs either way.

```python
with pytest.raises(SimplibsStyleError) as caught:
    normalize_code(91)

assert isinstance(caught.value, ValidationError)
```

* **`error_name`** pins the card; the message can be reworded freely, and the raiser's own test pins the rest.
* **The wrapped built-in** is asserted where users are told they may catch it; **`label`** only where it says *which* argument failed.
* **A refusal changes nothing.** After a refused call, assert that the state is as it was.
* **One representative case with the happy path** goes through `assert_exception_function` with `valid_params`
  ([Functions that refuse](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md#functions-that-refuse)).
* **When two arguments are wrong, say which is reported first only if the code documents it.** Otherwise a test freezes an implementation detail.
* **A raiser that has no `error_name`** is a gap in the code, not in the test: say so in the observations, and until it is fixed pin the class and the `label`.
* **Better not to guess the error of another library.** The class and the `error_name` of a dependency's refusal are taken from its code or its README. Where
  they disagree (the docstring of `register_all` named `StateError`, the README and the run `AlreadyExistsError`), assert what the run shows and say so in the
  observations; where neither names it, assert the general class only.

[▲ Back to top](#-table-of-contents)

---

## What to cover, per kind of code

When a new code file arrives, find its kind and start from that list. The tool, if any, is in the second column.

| Kind of code | Tool | Cases that belong in its test, besides the tool |
|---|---|---|
| **Constant** | plain; `assert_simple_object` for a `SimpleConstant` | The exact value; the type; its framing or length; the relation to its siblings. A family (`FG_BLACK … FG_WHITE`) is checked by index (`30 + i`) as well as by a hand-written table. |
| **Regular-expression term** | `assert_pattern` | Use full matching. Valid inputs with the captured groups; invalid ones: empty, only separators, a doubled or dangling separator, surrounding space, a trailing newline, a partial match, **non-ASCII digits** (`"٣"`, fullwidth `"１"`). If it is used with `search` or `sub`: one test inside a longer text and one that must *not* match inside a longer sequence. |
| **Preset table** (many one-line terms) | `assert_pattern` per row | One table and one parametrized test, plus **a behavior test beside it** for what a rendered string cannot show (atomic groups do not backtrack, flags apply only inside the group, `$` tolerates a trailing newline but `\Z` does not). |
| **Strict function** (validator, parser) | `assert_exception_function` for its raisers | Both sides of every boundary (`-1, 0, 255, 256`); wrong types including `None`; **`True`/`False` where a number is required**; a float with a whole value (`255.0`); a number written as text; containers. A function that "never raises" gets hostile inputs and an `is None` check. |
| **Normalizer** | plain | Every accepted spelling; the result's exact type (`type(x) is str`); **idempotence** (normalizing the result changes nothing). |
| **Action** | `assert_action` | The [companions below](#beside-the-tool-the-tests-that-go-next-to-a-contract): it gives what the function gives, it holds no state between calls, async runs through `acall`. |
| **Rule** | `assert_rule_contract` | The exact wording of one card for one failing value, with `assert_exception_function`. |
| **Validated type** | `assert_type_contract` | Nothing besides it; **put `True` in `invalid_values` for a number type**, and name the failing rule per value when the type holds several. |
| **`validate_*` wrapper** | `assert_validate_wrapper` | Nothing besides it; the logic is the rule's. |
| **Round trip** (serialization) | `assert_round_trip` | A type without `__eq__` gets `compare=`; a registered type is registered and removed by a fixture ([Environment](#environment-and-global-state)). |
| **Immutable value class** | plain | Read-only properties raise `AttributeError`; no `__dict__` when `__slots__` is used; equality, hash agreeing with equality, use in a `set` and as a dict key; `repr` (and `eval(repr(x)) == x` when it looks like a constructor call); operators return `NotImplemented` and raise `TypeError` on **both** sides (`a + x`, `x + a`); `sum([...])` when `__radd__` supports it. |
| **Builder function** | plain | The result equals the thing written by hand; keyword-only parameters refuse a positional value (`TypeError`); every argument is validated and named in the error. |
| **Registry** (register / get / list) | plain | Register, get, list in the documented order, a duplicate, an unknown key (its card lists what is registered); every test starts from a registry it set up ([Environment](#environment-and-global-state)). |
| **Rule instance built from rule classes and operators** | plain | A behavior table (value, expected result) instead of a contract tool, and a differential test that the instance agrees with the union of its parts over a seeded sample set. |
| **Function that warns on damaged input** | plain | The warning for damaged input, no warning for clean input, and the result that still comes back ([Warnings](#warnings)). |
| **Scanner that must not fail** | plain | Hostile and damaged inputs (empty, an unclosed block, only a delimiter) never raise and still give a usable result; a seeded set of samples (block F of the `conftest`) compared with a second way of doing the same. |
| **Step `str → str`** (a text cleaner) | plain; the contract tool of its profile or chain | **Idempotence** where the step is documented so (the result of the step is not changed by a second pass); damaged input returns the original text and one warning; the text between the removed parts is kept byte for byte, line endings included. |
| **Preset builder** (a function that builds a preset from a parameter) | plain | The result equals the preset written by hand for each value of the parameter; an unknown value is refused with its card. |
| **Chain with `>>`** | plain | The chain gives what the steps give one after another in the same order; the order matters, so one case changes when two steps are swapped. |
| **Regex constants** (plain `re` patterns, not terms) | plain | A table of texts the pattern must find and texts it must not, per constant, with the groups that come out; full matching, as for a term. |
| **Add-on registration** (`register_all`) | plain | It returns the registered keys, registers them, is idempotent and replaces by default; a conflict raises the error with the right `error_name`; the entry-point test skips with a reason when the package is not installed; the registry fixture isolates every test ([Environment](#environment-and-global-state)). |
| **Global switch / settings** | plain | The priority matrix, one case per combination; reading the environment again on every call; the scoped override wins over the global value but does not move it. |
| **Context manager that is also a decorator** | plain | The state inside the block and after it; after an exception; the exception is not swallowed; nesting; one instance reused in a row and inside itself; a decorated function calling itself; the `as` target; a misuse guard such as `__bool__` raising `ParamError`. |
| **File-system code** | plain + `tmp_path` | A real file in `tmp_path`, never a path of the machine; a missing path, a directory where a file is expected, an empty file; permissions, links and locks through [the platform fixtures](#platforms-and-the-file-system). |
| **Re-exports** | `test_public_api.py` | Identity with `is`, not equality: the root hands out the very objects of the sub-package. |

[▲ Back to top](#-table-of-contents)

---

## Beside the tool: the tests that go next to a contract

A tool call pins the generic contract ([the shared contract](section_testing_tools.md#the-shared-contract)). Three
companions stand next to it, in the same file. From `simplibs-text` (docstrings dropped, C1):

```python
SAMPLES = ["\n\n  a  \n\n\n\nb\t\n\n", "tidy\ntext\n", "", "   \n"]


def test_compact_preset_contract(subtests) -> None:
    assert_action(
        subtests,
        COMPACT,
        valid_values=SAMPLES,
        expected_outputs=["  a\nb\n", "tidy\ntext\n", "", ""],
        invalid_values=[5, None, b"x"],
        expected_exception_type=ValidationError,
        deep_check=False,
        verbose=False,
    )


def test_compact_preset_gives_what_the_function_gives() -> None:
    rng = random.Random(31)
    for _ in range(300):
        text = "".join(rng.choice("ab \t\n") for _ in range(rng.randint(0, 16)))
        assert COMPACT(text) == compact(text), repr(text)


def test_compact_preset_can_be_used_again_and_again() -> None:
    first = COMPACT("a  \n\n\n\nb")
    assert COMPACT("x \n\n\n\ny") == "x\ny"
    assert COMPACT("a  \n\n\n\nb") == first == "a\nb"
```

* **The contract**: one function, `test_<thing>_contract`. A **preset chain** is an instance, not a class, so it passes `deep_check=False`.
* **"Gives what the function gives"**: where an action and a function are two spellings of one thing, a seeded random comparison
  over a few hundred inputs ties them together. Seed it (`random.Random(31)`) and print the failing input (`repr(text)`).
* **The seeded sample set** is a **session fixture in `conftest.py`** (block F) when several files use it; a fixture used by one file stays in that file (the registry fixture lives in `test_register_all.py`).
* **"Holds no state"**: one shared instance used again gives the same result.
* **Options reach the function:** an action with options gets a plain test that each option is handed on, for example `CssOutline(line_comments=True, max_depth=1)(text) == ".a\n"`, a text where the options change the result.
* **Async**: the contract covers it; the real behavior (the file written, the hash returned) is one more test through
  `asyncio.run(Action(...).acall(value))`.
* **Behavior beside a preset table**: `START_STRING + Literal("ab") + END_STRING` composes; with `Flag.MULTILINE` `^` matches at every
  line and `\A` does not. These are plain tests with a `RegexPattern`, next to the table.

[▲ Back to top](#-table-of-contents)

---

## Warnings

A function that **warns** (on damaged input, on a deprecated spelling) is tested with plain `pytest`: one test for the warning that must come,
one for the input that must stay quiet, and one for a loop where the noise is not wanted.

```python
def test_damaged_input_warns() -> None:
    with pytest.warns(UserWarning, match="not closed"):
        outline("a { b: c")


def test_clean_input_does_not_warn() -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        outline("a { b: c }")


def test_damaged_samples_are_handled_quietly(samples) -> None:
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        for text in samples:
            assert outline(text) is not None, repr(text)
```

* **A warning that must come:** `pytest.warns(UserWarning, match=...)`. `match` is searched in the message, so a **distinctive fragment** is enough: pin *which* warning came, not its whole sentence (the same restraint as for errors, C4).
* **No warning at all:** `simplefilter("error")` inside `warnings.catch_warnings()` turns every warning into an exception, so the test fails on the first one.
* **Silence inside a loop:** hundreds of damaged inputs would print hundreds of warnings; `simplefilter("ignore")` inside `catch_warnings()` keeps the run readable and restores the filters when the block ends.
* **Count and order:** `warnings.catch_warnings(record=True)` with `simplefilter("always")` gives a list; assert its length and the category of each item, in order.
* **The stack level is not pinned:** which line a warning points at moves with every refactor and says nothing about the behavior.

*Why:* a warning is behavior the user sees, and "damaged input is survived and reported" is two facts that need two tests: the warning, and the result that still comes back.

[▲ Back to top](#-table-of-contents)

---

## Offsets and spans

Code that returns **positions** (a start and an end, a line and a column) is tested through **the text the positions cut out**, not through numbers counted by hand:

```python
def test_the_comment_span_cuts_out_the_comment() -> None:
    text = "a { b: c } /* x */"
    span = find_comment(text)
    assert text[span.start:span.end] == "/* x */"
```

* **Assert the slice.** `text[start:end] == "/* x */"` reads as the expectation itself; `(11, 18)` has to be counted again after every edit of the text.
* **A few numbers as anchors**, only where the number is the behavior: the first position is `0`, an empty result has `start == end`, the last span ends at `len(text)`.
* **A table of `(text, the slice that must come out)`** with `parametrize` covers the cases without a single hand-counted number.

*Why:* in the pilot about fifteen expectations were wrong because of hand counting and none because of the code. A miscounted number costs a failing run and a round of work; a slice cannot be miscounted.

[▲ Back to top](#-table-of-contents)

---

## Environment and global state

Under pytest the output is captured, so `sys.stdout` is **not a terminal**; CI machines (Linux, Windows, macOS) differ again. A test
that depends on the environment sets it ([principle 4](../README_GUIDE_TESTS.md#the-principles)).

```python
ENVIRONMENT_NAMES = ("NO_COLOR", "FORCE_COLOR", "TERM")


@pytest.fixture(autouse=True)
def restore_global_switch():
    saved = GLOBAL_SWITCH.enabled
    yield
    GLOBAL_SWITCH.enabled = saved


@pytest.fixture
def clean_environment(monkeypatch):
    for name in ENVIRONMENT_NAMES:
        monkeypatch.delenv(name, raising=False)
```

* **State is restored by an autouse fixture**, so no test has to remember to. The test *moves the attribute* (`SWITCH.enabled = …`);
  it never rebinds the name, because other modules hold the original object.
* **A registration is global, so a test that registers something removes it.** In a fixture, with `yield`:

  ```python
  @pytest.fixture
  def moment_registered():
      register_type(Moment, to_func=lambda m: {"at": m.at}, from_func=lambda d, t: t(d["at"]))
      yield
      unregister_type(Moment)
  ```

* **`clean_environment` is opt-in.** A test that reads the environment asks for it, then sets what it needs with `monkeypatch.setenv`.
  Never assign to `os.environ` directly; `monkeypatch` puts the real environment back.
* **`monkeypatch.setattr(sys, "stdout", fake)`** replaces the output. A fake is a tiny class (`FakeStream(is_tty)` with `isatty()`, `write`,
  `flush`); also test the odd streams: `None`, a closed stream, an object without `isatty`, an `isatty` that raises.
* **A test that needs a known state sets it**; it never relies on the default.
* **A registry is snapshotted and put back in place.** An autouse fixture copies every module-level registry before the test and, in `finally`, `clear()`s it and `update()`s it from the copy. It never rebinds the name, because other modules hold the original object ([conftest template](../templates/conftest.py.tmpl), block B).
* **A dependency's global switch is isolated by an autouse fixture** (`with styles_disabled(): yield`), so no printed line carries escape codes whatever `NO_COLOR` says on the machine (block A).
* **A real minimal object beats a mock.** `make_action(str.upper)` builds a real `Action` from a function and `dummy_action` is the smallest real one, so the test runs the library's own code and not a stand-in written to please it (block E).
* **Where a fixture lives.** One used by several files goes to the nearest `conftest.py`; one used by a single file stays in that file.
* **Import-time behavior** (a constant computed from the environment when the module loads) is tested by executing the module once more,
  without registering it. `importlib.reload` would put a new object into the module while the rest of the library keeps the old one:

  ```python
  spec = importlib.util.find_spec(MODULE_NAME)
  module = importlib.util.module_from_spec(spec)
  spec.loader.exec_module(module)
  ```

[▲ Back to top](#-table-of-contents)

---

## Platforms and the file system

* **Files live in `tmp_path`.** A test never touches a path of the machine it runs on.
* **What only some systems can do is a marker or a fixture, with a reason.** The model is the `conftest.py` of `simplibs-file`:

  | Name | What it does |
  |---|---|
  | `@pytest.mark.posix_only("permission bits")` | skipped on Windows |
  | `@pytest.mark.windows_only("locked files")` | skipped everywhere else |
  | `@pytest.mark.revocable_permissions` | needs `chmod` to really take access away; skipped on Windows and as root |
  | `symlink_or_skip(link, target, directory=False)` | creates a symlink, or skips where it is not allowed |
  | `hardlink_or_skip(source, alias)` | creates a hard link, or skips |
  | `lock_file(path)` | Windows only: holds a file exclusively, like an antivirus scanner would |

* **A skip carries its reason**, so the `-rs` summary tells whether a skip is meant to be there. A reasonless skip is a hidden hole.
* **Code that cannot run on a CI system at all** (a Windows-only branch seen from Linux) is the one case where `# pragma: no cover` is allowed,
  with the reason on the same line ([C7](../README_GUIDE_TESTS.md#the-conventions)); its test carries the marker.

[▲ Back to top](#-table-of-contents)

---

## Threads, async tasks and context variables

A context variable gives every thread and every async task its own value. The tests prove it with real threads and tasks; no plugin is needed.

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

* **Every wait has a timeout** and the thread is released in `finally` ([C8](../README_GUIDE_TESTS.md#the-conventions)), so a failing test fails
  instead of hanging the run.
* **Assert only what is guaranteed:** a value set in one thread does not appear in another. Do not assert that a new thread starts with
  the value of its parent.
* **Async:** run the coroutines with `asyncio.run(...)` inside a plain test. Two tasks started by `asyncio.gather`, the first inside the
  override and both yielding with `await asyncio.sleep(0)`, show that each task has its own context.

[▲ Back to top](#-table-of-contents)

---

## Definition folders: summary tests

A folder in which every file is one line (`RED = StyleDefiner(ANSI.FG_RED)`) gets **a test file per definition, like every other folder**: the mirror has no
exceptions, and `test_architecture.py` checks it. The test of one definition is short: the value, and what it produces. A pilot with thirty constants and
thirteen profiles went through this way to 100 %.

What a test of one file cannot see is the folder as a whole. Those checks are **one optional summary test** per folder; reach for it when the folder
holds more than a handful of definitions.

The file is `tests/integration/test_<folder>.py` (for example `tests/integration/test_standard_colors.py`). The folder `integration/` is outside the mirror,
so the architecture test does not ask for a source file behind it.

| Check | Why a per-file test cannot do it |
|---|---|
| **The folder holds exactly the expected files**, and **exports exactly the expected names** | A preset added without a table row, or forgotten in `__init__.py`, fails at once. |
| **Every file defines the object the folder exports** | A copy-paste slip in one file is found. |
| **Every name is the same object in the package and in the root** | The re-export chain is intact. |
| **No two definitions write the same value** | A duplicated code is found. |
| **The values** (a hand-written table) and **what they produce** | The definition itself. |
| **The relations**: `RED_BOLD == RED + BOLD` | These span several files. |

The two helpers every such file starts with:

```python
def exported() -> dict[str, Definer]:
    return {name: value for name, value in vars(folder).items() if isinstance(value, Definer)}


def module_names() -> set[str]:
    return {module.name for module in pkgutil.iter_modules(folder.__path__)}
```

To reach the *file* behind a name, use `sys.modules[f"{folder.__name__}.{name}"]`: after `from .RED import RED` the package
attribute `RED` is the object, not the module.

[▲ Back to top](#-table-of-contents)

---

## Summary tests

Four tests look at the library as a whole. Each lives in the root of `tests/` or at the folder it guards, and the failing test is the
reminder to decide.

### `test_public_api.py`: the one place a user meets the library

The names are written out **by hand, in groups**, and checked. From `simplibs-extractor` (docstrings dropped):

```python
EXPECTED = {
    # Running an extraction
    "extract", "extract_many", "extract_here",
    # Data objects
    "Entry", "ExtractionConfig", "ExtractionResult",
    # Annotations and constants
    "FileStatus", "OutputFormat", "DEFAULT_PROFILE_KEY",
}


def test_the_public_names_are_exactly_the_agreed_ones() -> None:
    assert set(extractor.__all__) == EXPECTED
    assert len(extractor.__all__) == 31
```

The checks, each a short test:

* `__all__` equals the expected set, with a count, and has **no duplicates**;
* every listed name can be read from the root (parametrized over `sorted(EXPECTED)`);
* **`from <package> import *` brings exactly `__all__`**;
* **nothing else is public**: the public non-underscore names of the root, minus `__all__`, are only the package's own sub-packages;
* every name is of the right kind (callable, a class, an instance) and is **the same object** as in its sub-package (`is`);
* names that must **not** be in the root (a CLI runner kept in `cli`) are asserted absent;
* a sub-package that has an `__all__` of its own gets a **`DOMAINS` table** written out by hand (sub-package, its names) and one parametrized test: its `__all__` equals the table, has no duplicates, and every listed name can be read from it;
* the documented values of the root's constants;
* the **`py.typed`** marker is next to the package: `(Path(pkg.__file__).parent / "py.typed").is_file()`.

The `DOMAINS` table and the identity of a root name with the object of its sub-package, from `simplibs-extractor-css` (confirmed by a run; two of its four
domains shown, docstrings dropped):

```python
# The sub-packages that have an `__all__` of their own, written out by hand.
DOMAINS: dict[str, set[str]] = {
    "actions": {"CssOutline", "RemoveCssImports", "StripCssComments"},
    "presets": {"CSS_LINE_CLEAN", "CSS_LINE_NO_IMPORTS", "CSS_LINE_OUTLINE", "CSS_PLAIN_CLEAN", "CSS_PLAIN_NO_IMPORTS", "CSS_PLAIN_OUTLINE"},
}


@pytest.mark.parametrize("domain", sorted(DOMAINS))
def test_a_sub_package_lists_exactly_its_agreed_names(domain: str) -> None:
    module = importlib.import_module(f"simplibs.{PACKAGE_NAME}.{domain}")
    assert set(module.__all__) == DOMAINS[domain]
    assert len(module.__all__) == len(set(module.__all__))
    assert all(hasattr(module, name) for name in module.__all__)


def test_register_all_is_the_very_function_of_the_plugin_package() -> None:
    plugin = importlib.import_module(f"simplibs.{PACKAGE_NAME}.plugin")
    assert package.register_all is plugin.register_all
```

The file is named `test_public_api.py` in every library and starts from [the template](../../../src/simplibs/guide/templates/files/test_public_api.py.tmpl).

### The shape of a package

For a package that follows a rule ("one action for every function", "one chain for every recipe") a test states the rule and compares
the two lists (`text`: thirty functions, thirty actions, each exported under its own name, none exported from the root).

### The argument sweep

A library with many public functions that take the same first argument has **one table of all of them** and one parametrized test, in `tests/integration/`, because it belongs to no single file.
From `simplibs-text`:

```python
FUNCTIONS = {
    "compact": (compact, ()),
    "keep_between": (keep_between, ("[", "]")),
    "replace_matches": (replace_matches, ("a", "b")),
}


@pytest.mark.parametrize("name", sorted(FUNCTIONS))
@pytest.mark.parametrize("text", [5, None, b"abc", ["a"], 1.5], ids=["int", "None", "bytes", "list", "float"])
def test_every_function_rejects_a_text_that_is_not_a_str(name, text) -> None:
    function, extra = FUNCTIONS[name]
    with pytest.raises(ValidationError):
        function(text, *extra)
```

A second table, `BAD_OPTIONS = {"indent: negative prefix": lambda: indent("a", -1), …}`, collects one wrong call per option, and one test runs each.
A new public function is added to the table; a missing one is the reminder.

### The architecture test

`tests/test_architecture.py` reads the sources with `ast` and checks the rules of the library's layout, so they do not live only in a document.
In `simplibs-extractor` it checks that:

* the folders are layers in a fixed order (`annotations`, `constants`, `definitions`, `registry`, `logic`, …) and a layer imports only from layers **to its left**;
* **every file is named after the one thing it defines** (`register_profile.py` defines `register_profile`);
* **every file ends with its design notes** (`_DESIGN_NOTES` is the last statement), except the definition files named in `DEFINITION_FILES`;
* **`tests/` mirrors `src/` in both directions**: every source file has its test file, and no test file is left behind after a rename.

It is the mechanical half of this guide, and **every library has it**: the general checks always, the layer check only where the folders are layers
([template](../../../src/simplibs/guide/templates/files/test_architecture.py.tmpl)).

[▲ Back to top](#-table-of-contents)

---

## Tests of the testing tools themselves

When a library ships a testing tool, the tool has tests of its own, in the mirrored `testing/` folder. Two things differ from ordinary tests:

* **A recorder stands in for `subtests`.** With the real fixture a failing check fails the test, which is exactly what must not happen when a
  test wants to see that a check **does** fail. A recorder writes down which subtests passed and which failed, with the message, and lets every
  other exception through:

  ```python
  class Recorder:
      def __init__(self) -> None:
          self.passed: list[str] = []
          self.failed: dict[str, str] = {}

      @contextlib.contextmanager
      def test(self, msg=None, *args, **kwargs):
          name = msg if msg is not None else kwargs.get("name", "")
          try:
              yield
          except AssertionError as exc:
              self.failed[name] = str(exc)
          else:
              self.passed.append(name)


  @pytest.fixture
  def recorder() -> Recorder:
      return Recorder()
  ```

  The recorder needs the tool to open subtests, so these calls pass `verbose=True`.
* **A `make_*` fixture builds an object that is correct by default**, and a test changes **one** thing (`make_profile(description="")`) and asserts that
  exactly that is reported.

Besides these, **one test per tool uses the real `subtests` fixture** on a correct input, to prove the tool really works with pytest.

[▲ Back to top](#-table-of-contents)

---

## Two cases of validated types

* A numeric type has `True` among its invalid values; how the type refuses it is in the code guide (8.2).
* A type built on a regular expression also gets a trailing newline (`"abc\n"`, which `$` lets through) and, for a class
  of ASCII digits, a digit of another script (`"٣"`) among its invalid values.

## Mass changes of a suite

A change across hundreds of tests (docstrings, `-> None`, `Any`) is made by a script that reads the files with `ast`, and
the number of tests is compared before and after. A change that adds an argument checks for a `**kwargs` that already holds it.

## Verifying the tests

Coverage and its floor are in [README_GUIDE_TESTS](../README_GUIDE_TESTS.md#coverage). Two more layers answer other questions.

1. **Can they fail?** *(mutation check by hand; not automated yet)* Copy the library, break it in a few places and confirm that tests fail.
   Typical mutations: change a constant, drop a branch, swap the order of two arguments, delete a restore, drop an `isinstance(…, bool)` guard.
   It is cheap and should be repeated for every new file group; coverage cannot tell you this.
2. **Do they run everywhere?** The CI matrix of three systems and four Python versions ([section_testing_setup](section_testing_setup.md)).

**When an AI writes the tests**, it can run them only with what its sandbox has. It may have no network, no `pytest` and no `simplibs-*` packages;
it then reads the code and the tools' READMEs, says what it could not run, and the author's run on the real machine is the verification: the
summary line and the coverage table are reported back. What a rehearsal in the sandbox may and may not prove is in
[the workflow](../../collaboration/README_GUIDE_WORKFLOW.md#what-can-and-cannot-be-verified-in-the-sandbox).

[▲ Back to top](#-table-of-contents)

---

## Gotchas found in practice

| What happened / what to know | What to do |
|---|---|
| `"_DESIGN_NOTES".isupper()` is `True`, so a scan for "uppercase names" picks up the private notes constant. | Also exclude names that start with `_`. |
| `True` and `False` are integers, so `isinstance(x, int)` accepts them. | `True`/`False` in every numeric table, `1`/`0` in every `bool` table. |
| `\d` accepts non-ASCII digits (Arabic-Indic, fullwidth). | `"٣"` and `"１"` in the refused table of every digit pattern. |
| `match` or `search` accepts surrounding text; `$` accepts a trailing newline. | Test patterns with full matching and include `"1\n"`. |
| After `from .RED import RED` the package attribute `RED` is the object, not the module. | Reach the module through `sys.modules`. |
| `isatty()` of a closed stream raises `ValueError`; a windowed program has `sys.stdout = None`. | Fake both. |
| Under pytest the output is not a terminal; the default of a terminal-aware switch is `False`. | Set the state the test needs. |
| `importlib.reload` of a module that holds a global object creates a second object. | Execute a fresh copy of the module without registering it. |
| A thread test without timeouts hangs the run when it fails. | `wait(timeout=…)`, `join(timeout=…)`, release in `finally`. |
| `subtests` is **not** a `pytest.Item`; that annotation is wrong. | Annotate it `Any` ([C2](../README_GUIDE_TESTS.md#the-conventions)). |
| A registered type or a changed switch leaks into the tests that run after it. | Register in a fixture and undo it after `yield`. |
| A skipped test with no reason hides a hole in the platform coverage. | Give every marker and every `pytest.skip` a reason; `addopts = "-rs"` lists them. |
| An unused `import pytest` in a test module. | Remove it; the only imports are what the file uses. |

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **Tests of the `tools` kind** (functions and decorators outside a class: `create_simple_object`, `randomize_value`) have no recipe; until a library has
  them the rule is plain `pytest` and a table.
* **A shared test-support module** for fakes that repeat (`FakeStream` lives in `extractor/cli/conftest.py`, other fakes inside test files) is open.
* **Mutation testing as a tool** is done by hand.

[▲ Back to top](#-table-of-contents)
