# 🧪 Testing tools: the catalog

Status: 🟡 **in use**. Described from their code, READMEs and real tests; each card has a *Confirmed by* line saying what it rests on, and a tool marked *unused so far* has no test in the material.

The testing tools other than [`assert_exception_function`](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md): what each one checks, when to reach
for it, one example and the traps. **The guide owns *when and how we use a tool*; the README of the library that ships
it owns the parameters.** Parameters are therefore not repeated here, each card links to the README that has them.

---

## 🧭 Table of Contents

* [The shared contract](#the-shared-contract)
* [Where the tools differ](#where-the-tools-differ)
* [`assert_rule_contract`](#assert_rule_contract)
* [`assert_action` and `assert_action_alias`](#assert_action-and-assert_action_alias)
* [`assert_type_contract`](#assert_type_contract)
* [`assert_validate_wrapper`](#assert_validate_wrapper)
* [`assert_pattern`](#assert_pattern)
* [`assert_exception_class` and `exceptions_bulk_test`](#assert_exception_class-and-exceptions_bulk_test)
* [`assert_profile`](#assert_profile)
* [The object family](#the-object-family)
* [`assert_round_trip`](#assert_round_trip)
* [Blades and atomic asserts](#blades-and-atomic-asserts)
* [Open questions](#open-questions)

[⬅️ Back to README_GUIDE_TESTS](../README_GUIDE_TESTS.md)

---

## The shared contract

The tools are built the same way, so once you know one you can read the rest:

* **A facade over small asserts.** One call runs a fixed sequence of focused checks. With `verbose=False` the first failing check stops it; with `verbose=True` every check is its own subtest, so one run shows everything that is wrong.
* **`subtests` first, everything else by keyword.** The options are keyword-only.
* **`verbose` and `intro`.** Most tools default to `verbose=True`; our convention is to pass `verbose=False` in every call ([C3](../README_GUIDE_TESTS.md#the-conventions))
  and to switch to `True` for a moment when a contract fails and you want to see all of it. `intro` prefixes the subtest
  names and is left alone in our tests, the tool derives a readable prefix itself (the rule's or action's class name,
  the profile's key). One exception: when a test calls the same tool **twice**, the second call gets an `intro`, otherwise both calls
  produce identical subtest names and a failing report cannot say which one failed.
* **The default of `verbose` is going to change.** At 1.0.0 of the libraries the default becomes `False`, so that the convention and the default are one; until then every call passes `verbose=False`.
* **A stricter tool is a new minor version.** When a change makes a tool fail where it used to pass, the library that ships it publishes a new minor version and says so in its CHANGELOG under *Changed*; the behaviour of the tools is not promised to be stable before 1.0.0, and the README of a tool says so.
* **The README of a tool** lies in `docs/testing/` of the library that ships it and is named `README_TESTING_<TOOL>.md` (the name of the tool in upper case, for example `README_TESTING_ASSERT_ACTION.md`). Older libraries use other names; they are brought in line when the library is next touched.
* **`UNSET` or `None` means "do not check this".** Where a field is not passed, nothing about it is asserted.
* **`deep_check`** (default `True` in most of them) adds the checks that need construction or reflection.
* **The tool pins the generic contract; a focused test sits beside it.** The wording of one particular card, an
  edge case of one value, a real file: these are separate tests next to the call, never folded into it.

[▲ Back to top](#-table-of-contents)

---

## Where the tools differ

The differences that cause mistakes when you move from one tool to another:

| Tool | Cases are passed as | Constructor guard expects | `deep_check` default | A mistake in the call itself raises |
|---|---|---|---|---|
| `assert_exception_function` | `valid_params` / `invalid_params` (a `tuple` or `Kwargs`) | n/a | `True` | see [its guide](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md) |
| `assert_rule_contract` | `valid_values` / `invalid_values` | `ParamError` | `True` | `AssertionError`, before any check runs |
| `assert_action` | `valid_values` + `expected_outputs`, `invalid_values` | `ValidationError` (parameter `construction_exception_type`) | `True` | `ValueError` for contradictory options, `AssertionError` for a non-`Action` |
| `assert_type_contract` | `valid_values` / `invalid_values` | not checked (the tool passes no `rule_factory`) | `True` | no guard of its own |
| `assert_validate_wrapper` | **one** `valid_value` and **one** `invalid_value` | n/a | no such option | no guard of its own |
| `assert_pattern` | `matches` / `non_matches` / `finds` | n/a | no such option | `TypeError` |
| `exceptions_bulk_test` | a list of items | per item | **`False`** (opposite of the function tool) | `AssertionError` for an unsupported item, inside a subtest |
| `assert_round_trip` | `value` (+ `annotation`) | n/a | no such option | no guard of its own |
| `assert_profile` | `included` / `excluded` (paths) and `step_cases` (text in, text out) | n/a | no such option | `AssertionError`, always: also for a path in both lists |
| `assert_simple_object` | a class plus optional `test_*` values | n/a | `True` | no guard of its own; a failure arrives as `Failed` (`pytest.fail`), not as `AssertionError` |

Never rely on a default when moving between tools; pass what you mean. The last column tells a failed contract from a wrongly written call: when
a test dies with one of these errors before any subtest runs, the call is wrong, not the code under test.

[▲ Back to top](#-table-of-contents)

---

## `assert_rule_contract`

* **Tests:** a `Rule` **class** (a subclass of `Rule`). Six checks in a fixed order: the boolean contract (`is_valid()` and `__call__`), the
  `validate()` mode matrix, the diagnostic card (`build_exception()`), the `describe()` text, `__slots__`, and, with
  `deep_check`, the constructor's `ParamError` guard.
* **Use when:** every rule. One call per rule replaces most of a hand-written test module.
* **Confirmed by:** real tests of the libraries; the example below is one of them.
* **Not for:** the exact wording of one card (`problem`, `how_to_fix`) for one value. That is a second test beside the call,
  written with [`assert_exception_function`](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md).
* **Not for:** an **instance** composed from rule classes with operators; it has no class of its own to pin, so it gets a behavior table (value, expected result) and, beside it, a check that it agrees with its parts ([recipes](section_testing_recipes.md#what-to-cover-per-kind-of-code)).

```python
def test_is_empty_dir_contract(subtests, tmp_path) -> None:
    empty = tmp_path / "empty"
    empty.mkdir()
    full = tmp_path / "full"
    full.mkdir()
    (full / "x.txt").write_text("x")

    assert_rule_contract(
        subtests,
        rule=IsEmptyDir(),
        valid_values=[empty, str(empty)],
        invalid_values=[full, tmp_path / "missing", "", "   ", "a\0b", None, 5, b"x", []],
        expected_error_name="IS_EMPTY_DIR_ERROR",
        expected_description="empty directory",
        verbose=False,
    )
```

Watch for:

* **Put the awkward values in `invalid_values`**: `None`, a wrong type, an empty string, the near miss.
* **`expected_error_name` and `expected_exception_type`** take one value for all, or a sequence matched to `invalid_values` by index.
* **`expected_description`** pins `describe()` exactly; without it only "non-empty text, never raises" is checked.
* **`check_value=False`** for a rule that reports a transformed value (a composition); `check_slots=False` only for a rule that keeps a `__dict__` on purpose.
* **The constructor guard** runs only when `rule_factory` and `invalid_init_params` are both given. `invalid_init_params` without `rule_factory`, or together with `deep_check=False`, is a mistake of the test and fails at once with `AssertionError`, because the check would silently never run.
* **A long `invalid_values` table** is where `verbose=True` pays off while you fix it: one run shows every value that is wrong, not only the first.

The six checks are separate **blades** (in `testing/asserts/` of `simplibs-rules`) and can be called alone, but the contract call is the way; a blade alone is for a case the contract cannot express:

| Check | Blade | What it asserts | Call it alone when |
|---|---|---|---|
| 1 | `assert_rule_is_valid` | `is_valid()` and `rule(value)` return the literal `True` / `False` and never raise | never needed; it is in the contract |
| 2 | `assert_rule_validate` | `validate()` in its three modes (default, `return_value=True`, `return_bool=True`) | never needed; it is in the contract |
| 3 | `assert_rule_build_exception` | the card built for an invalid value: `label`, `context`, `value`, and with `deep_check` a non-empty `expected`, `problem`, `how_to_fix` | never needed; tune it through `sample_label`, `sample_context` and `check_value` of the contract |
| 4 | `assert_rule_describe` | `describe()` returns non-empty text and never raises; the exact text only with `expected_description` | an instance with options whose text differs: the contract pins one text, so pin the others with one call each |
| 5 | `assert_rule_slots` | the instance has no `__dict__` (the message names every class in the MRO without `__slots__`) | never needed; `check_slots=False` in the contract turns it off |
| 6 | `assert_rule_param_error` | the constructor refuses each `(args, kwargs)` pair with `ParamError` | a rule that can be built by more than one factory: one call per factory |

[README of the tool](https://github.com/simplibs/simplibs-rules/blob/main/docs/testing/README_TESTING_ASSERTS_RULE_CONTRACT.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_action` and `assert_action_alias`

* **Tests:** an `Action` instance, sync or `async def`: every valid input gives the expected output, every invalid input raises,
  the declared input and output types, and, with `deep_check`, the constructor's refusals. The async case needs no extra
  option; it is detected.
* **Use when:** every action. The contract call is always **one function `test_<action>_contract`**.
* **Confirmed by:** the pilot of `simplibs-extractor-css`; the two examples below ran.
* **Beside it,** a test that the action gives **what the function gives** (same text in, same result out), see
  [section_testing_recipes](section_testing_recipes.md).

```python
SAMPLES = ["myVarName", "my var", ""]


def test_to_pascal_case_contract(subtests) -> None:
    assert_action(
        subtests,
        ToPascalCase(),
        valid_values=SAMPLES,
        expected_outputs=["MyVarName", "MyVar", ""],
        invalid_values=[5, None, b"x"],
        expected_exception_type=ValidationError,
        expected_input_type=str,
        expected_output_type=str,
        verbose=False,
    )
```

Watch for:

* **`expected_outputs` is matched by index** and is required whenever `valid_values` is given.
* **The constructor check** needs `action_class` and `invalid_init_params`; its exception type is
  `construction_exception_type`, which defaults to `ValidationError` ([the table above](#where-the-tools-differ)).
* **An async action called synchronously must refuse**; the tool checks it.
* **Contradictory options are a mistake of the test**, not a failed contract: `invalid_init_params` without `action_class`, `expected_outputs` without `valid_values` (or the reverse), or the type options and `invalid_init_params` together with `deep_check=False`. They raise `ValueError` before any check runs, because the check would silently never run.
* **A preset chain** (an instance, not a class) is checked with `deep_check=False`, because there is no class to construct. Give it no `expected_input_type` or `expected_output_type` either: they need `deep_check` and would be refused.
* **Three blades** run inside the contract and can be called alone: `assert_action_construction` (the constructor's refusals; needs `action_class` and `invalid_init_params`), `assert_action_output` (valid values give the expected outputs; `is_async`) and `assert_action_raises` (invalid values raise; `is_async`). Alone they are for an action whose output cannot be pinned (a time, a random value): `assert_action` requires `expected_outputs`, so such an action gets `assert_action_raises` and `assert_action_construction` plus a plain test for the output.

From `simplibs-extractor-css` (confirmed by a run, docstrings dropped), an action **with options** and a **preset chain**:

```python
def test_css_outline_contract(subtests) -> None:
    assert_action(
        subtests,
        CssOutline(),
        valid_values=SAMPLES,
        expected_outputs=[".a\n  .b\n", "", ""],
        invalid_values=[5, None, b"x"],
        expected_exception_type=ValidationError,
        expected_input_type=str,
        expected_output_type=str,
        action_class=CssOutline,
        invalid_init_params=[((), {"max_depth": 0}), ((), {"max_depth": -1}), ((), {"line_comments": 5})],
        verbose=False,
    )


def test_css_line_clean_contract(subtests) -> None:
    assert_action(
        subtests,
        CSS_LINE_CLEAN,
        valid_values=SAMPLES,
        expected_outputs=["@use 'a';\n.a { color: red; }\n\n.b { margin: 0 auto; }\n", ".a{}\n", ""],
        invalid_values=[5, None, b"x"],
        expected_exception_type=ValidationError,
        deep_check=False,
        verbose=False,
    )
```

* **`invalid_init_params`** is a list of `(args, kwargs)` pairs, one per refused construction: here two depths out of range and a flag that is not a bool.
* **A preset chain** has no class to construct, so it passes `deep_check=False` and no `action_class`.
* **An action with options** gets one more plain test beside the contract: that each option reaches the function ([recipes](section_testing_recipes.md#beside-the-tool-the-tests-that-go-next-to-a-contract)).

**`assert_action_alias(subtests, alias, canonical, sample_action=…, sample_input=…, expected_output=…)`** checks that an alias *is*
the canonical object (`alias is canonical`) and, with a sample, that it runs to the same result. `sample_action` and `expected_output` come as a pair
(one without the other is a `ValueError`); the sample action may be async, it is run for you. The two subtests are `test_alias_is_canonical` and `test_smoke_run`.

[README of `assert_action`](https://github.com/simplibs/simplibs-actions/blob/main/docs/README_TESTING_ASSERT_ACTION.md) ·
[README of `assert_action_alias`](https://github.com/simplibs/simplibs-actions/blob/main/docs/README_TESTING_ASSERT_ACTION_ALIAS.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_type_contract`

* **Tests:** a validated type (`validated_type(...)` or `Annotated[type_, *rules]`). It decomposes the type into its `Rule` tree, hands the
  whole battery to `assert_rule_contract`, and, by default, checks the type inside `@validate_call` through
  `assert_type_validate_call_integration` (every valid value is accepted by the decorated function, every invalid one raises `ValidationError`; the value that comes back is not compared with the one that went in).
* **Use when:** every annotation of the library.
* **Confirmed by:** `simplibs-types`; the examples below come from its tests.
* **Not for:** the logic of the rules inside the type; that is the rules' own test.

```python
def test_byte_count_contract(subtests) -> None:
    assert_type_contract(
        subtests,
        type_=ByteCount,
        valid_values=[1, 8192, 1_048_576],
        invalid_values=[0, -1, True, 1.5, "1", None],
        verbose=False,
    )
```

Watch for: **`True` belongs in `invalid_values` for a number type**, because `bool` is an `int`; the contract has to say
whether it is accepted. `assert_type_validate_call_integration(subtests, type_=…, valid_values=…, invalid_values=…)` can be called on its own.

In `simplibs-types` a type with several rules passes **`expected_error_name` as a list**, one name per invalid value, and a comment on each value says which rule fails:

```python
invalid_values=[
    [],      # fails on NOT_EMPTY
    [1, 1],  # fails on ALL_UNIQUE
],
expected_error_name=["NOT_EMPTY_ERROR", "ALL_UNIQUE_ERROR"],
```

A parametrized type is built inside the test (`two_item_list = list_length(2)`).

**`expected_description`** pins the `describe()` text of the decomposed rule (it is passed on to `assert_rule_contract`). The constructor guard of the rules is **not** reached through this tool, because it passes no `rule_factory`; test it on the rule itself.

[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERTS_TYPE_CONTRACT.md) ·
[README of the integration probe](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_validate_wrapper`

* **Tests:** that a `validate_*` convenience function stays in step with the `*_rule` factory it wraps, in both directions: every parameter of the
  factory is also on the wrapper, plus the four standard control parameters (`value_name`, `context`, `return_bool`, `return_value`), and the wrapper has
  nothing more (the value it validates and the control parameters do not count). A valid value is accepted and returned with `return_value=True`; an invalid
  one gives `False` under `return_bool=True` and otherwise raises `expected_exception_type` (default `ValidationError`).
* **Use when:** a library has `validate_*` / `*_rule` pairs. It catches the drift where a parameter is added to one and forgotten on the other.
* **Confirmed by:** the tests of `simplibs-validate`, one per `validate_*` function.
* **Not for:** which values pass; that is `assert_rule_contract` on the composed rule.

```python
def test_validate_int_contract(subtests) -> None:
    assert_validate_wrapper(
        subtests,
        validate_func=validate_int,
        rule_factory=integer_rule,
        valid_value=10,
        invalid_value="10_as_string",
        sample_params={"greater_than": 0, "divisible_by": 2},
        verbose=False,
    )
```

One such test per `validate_*` function in `simplibs-validate`. `sample_params` are keyword arguments for the factory, chosen so that `valid_value` passes with them.

[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERTS_VALIDATE_WARPER.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_pattern`

* **Tests:** a `Regex` node: the exact pattern string it renders, the texts that must **fully** match, the texts that must **not**, and, with `finds`,
  what a *search* returns in a longer text (for lookarounds that only make sense in context).
* **Use when:** every preset and every term built on `simplibs-regex`.
* **Confirmed by:** the code and the README of the tool.

```python
def test_digit(subtests) -> None:
    assert_pattern(subtests, DIGIT, "\\d", matches=["5"], non_matches=["a", "55"], verbose=False)
```

Watch for: import it from `simplibs.regex.testing`, it is not exported by `simplibs.regex`. **`flags=`** (a `frozenset` of `Flag`) tests a term under flags; **`matches=[""]`** is how a zero-width anchor is asserted. A folder of presets is one table and one parametrized test, with plain behavior tests beside it ([recipes](section_testing_recipes.md#beside-the-tool-the-tests-that-go-next-to-a-contract)). **`matches` and `non_matches` are lists, never a bare string** (it would be read character by character); the tool refuses that, and any argument of the wrong type, with `TypeError`.

[README of the tool](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_TESTING.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_exception_class` and `exceptions_bulk_test`

* **`assert_exception_class(subtests, MyError)`** tests a custom exception class: the inheritance hierarchy (a gate: when it is broken nothing else runs),
  the class defaults and, with `deep_check`, the constructor and the public API with the serializers (`to_dict`, `to_json`, …). It returns the instance created in the defaults phase.
* **Use when:** a library defines its **own exception classes**. One call, one test per class (*confirmed by* the README of the toolkit and its examples):

```python
def test_conversion_error_basic_contract(subtests) -> None:
    assert_exception_class(subtests, ConversionError, expected_parents=SimpleError)
```

Watch for:

* **The inheritance check is a gate.** A class that is not a `BaseException` and a `SimpleExceptionData` stops the run there, so one broken base gives one clear failure instead of a pile of crashes. `expected_parents` takes one class or a tuple of them.
* **The defaults phase reads only what the class body declares itself** (`exc_class.__dict__`). A default inherited from a parent is not checked here.
* **How strictly texts are compared:** by default a field matches when it *contains* the expected text; `startswith=True` asks for a prefix and `exact_match=True` for equality. The constructor phase always compares exactly.
* **`verbose_constructor`** keeps the constructor phase as one subtest, even with `verbose=True`; switch it on only when the constructor fails and you want every field listed.
* **`deep_check=False` is the quick pass:** inheritance and defaults only. It says nothing about the constructor or the serializers.
* **The returned instance** is a parameterless one; it is meant for a plain test beside the call, for example how `str()` of the class looks.

* **`exceptions_bulk_test`** runs a matrix of classes, `FuncCase` scenarios and validation functions in one test. *Unused so far*; every library tests
  its raisers one by one. An unsupported item is an `AssertionError` raised inside a subtest named `unknown_item`: with `verbose=True` the run goes on, with `verbose=False` it stops.

[README of the testing toolkit](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/README_TESTING.md)
(its `orchestrators/` folder has `README_CLASS.md` and `README_BULK_TEST.md`)

[▲ Back to top](#-table-of-contents)

---

## `assert_profile`

* **Tests:** a `Profile` of `simplibs-extractor` from data: its key, output name and description, which files it takes and which it refuses, and what its steps do to a text for each suffix.
* **Use when:** every profile. The contract call is **one function `test_<profile>_contract`**, with plain tests beside it for what the data cannot say ([below](#assert_profile)).
  Confirmed by the pilot: three profiles of `simplibs-extractor-css`, all passed. Its parameters and the subtests it opens are in [`README_EXTRACTOR_TESTING`](https://github.com/simplibs/simplibs-extractor/blob/main/docs/README_EXTRACTOR_TESTING.md); the call below is the confirmed shape.

```python
def test_css_code_clean_contract(subtests) -> None:
    assert_profile(
        subtests,
        CSS_CODE_CLEAN,
        expected_key="css/code-clean",
        expected_output_name="css_code_clean.md",
        expected_description="Stylesheets without comments and extra blank lines (imports stay)",
        included=("style.css", "src/a.scss", "styles/theme/b.less", "THEME.CSS", "node_modules/pkg/a.css", "dist/app.min.css"),
        excluded=("readme.md", "a.js", ".hidden.css", "src/.hidden.scss", "noext", "a.css.bak", "a.sass", ".css"),
        step_cases={
            ".css": [("/* c */\n.a{b:c} // keep\n\n\n.d{}\n", ".a{b:c} // keep\n\n.d{}\n")],
            ".scss": [("// c\n.a{b:c} // gone\n\n\n.d{}\n", ".a{b:c}\n\n.d{}\n")],
        },
        unchanged_suffixes=(".txt", ".sass", ".js"),
        cover_all_suffixes=True,
        verbose=False,
    )
```

* **`included` and `excluded`** are file names. A good set mixes the plain cases (a name, a nested path, an upper-case suffix) with the edge ones (a dot file, no extension, a doubled suffix such as `a.css.bak`, a bare `.css`).
* **`step_cases`** maps a suffix to pairs of *text in, text out*; **`unchanged_suffixes`** lists the suffixes whose text must come out as it went in. A profile **without steps** passes only `unchanged_suffixes` (and `steps is None` is asserted beside it).
* **A profile with many names and cases** is where `verbose=True` pays off while you fix it: one run lists every name and case that is wrong.
* **Three blades** stand behind the call (from `simplibs.extractor.testing.asserts`): `assert_profile_identity` (key, one-line description, output name; always runs), `assert_profile_selection` (which paths the include and exclude rules take; runs when `included` or `excluded` is given) and `assert_profile_steps` (what the steps do to a text, per suffix; runs when `step_cases`, `unchanged_suffixes` or `cover_all_suffixes` is given). A blade with no data is skipped, so you rarely need one alone; the useful case is `assert_profile_selection` for a family of profiles that share one rule, with one table of paths checked against each.
* **Beside the call**, three plain tests per profile, short and identical in shape: the profile takes the library's base rule (`CSS_CODE_CLEAN.include is CSS_BASE`), it leaves nothing out (`exclude is None`), and each suffix uses the expected preset (`CSS_CODE_CLEAN.steps[".css"] is CSS_PLAIN_CLEAN`).

[▲ Back to top](#-table-of-contents)

---

## The object family

* **`assert_simple_object(subtests, Class, …)`** tests a `SimpleConstant` / `SimpleObject` blueprint: inheritance, instantiation, values, reactivity,
  mutability, and, with `deep_check`, mixin injection and the internal hooks. Phases: shallow, then the parameters you pass, then deep.
  It returns the instance it created; when the instance cannot be created it returns `None` and stops, so you get one failure, not a chain of them.
* **`assert_simple_mixin(subtests, Mixin, test_class=…)`** tests one mixin: inheritance, that it attaches, that the slots, attributes and methods it
  promises exist, and the values of the slots.
* **`bulk_test(subtests, items)`** runs a batch of both in one call; an item is a class, a `(class, mixins)` or `(mixin, class)` tuple, or an
  `ObjectCase` / `MixinCase`. An unsupported item raises `AssertionError` **outside any subtest** and ends the whole run.
* **Use when:** a library's types are `SimpleConstant` / `SimpleObject` blueprints or mixins. So far the `logger` is the only library that does.
* **Confirmed by:** the code and the READMEs; real tests exist only in `simplibs-logger`.

```python
def test_age(subtests) -> None:
    assert_simple_object(
        subtests,
        Age,
        test_value_change=25,
        test_mutability=30,
        test_immutability=40,
        verbose=False,
    )
```

Watch for:

* **`test_immutability` needs a value that is valid for the class and different from the current one.** The tool checks that first (subtest `new_value_is_acceptable`); before, any exception counted as "refused", so a bad value passed without proving anything. Give a plain value: an `InnerValue` is assigned as it is, not unwrapped, although the parameter is typed `Any | InnerValue`.
* **`test_value_change` is shown in detail only in the first phase that runs it** (with `verbose=True`); later phases fold it into their own subtest. The verdict is the same, the report shorter.
* **A class whose value may be `None` cannot pass the check of `_validate` under `deep_check`**, because the tool takes `None` as "never valid". Use `deep_check=False` and test `_validate` beside it by hand.
* **A failure arrives as `Failed` (`pytest.fail`), not as `AssertionError`;** only `bulk_test` raises `AssertionError`.
* **Two names to watch:** `assert_class_inheritance` exists in both `simplibs.object.testing` and `simplibs.exception.testing` with a different meaning (importing both under one name silently keeps the last), and `import simplibs.object.testing.assert_simple_object as x` gives the function, not the module.

Do not confuse `bulk_test` of the object package with `exceptions_bulk_test`; they are different packages with different items (`exceptions_bulk_test` reports an unsupported item as a subtest and goes on).

[Overview](https://github.com/simplibs/simplibs-object/blob/main/docs/testing/README_TESTING_OVERVIEW.md) ·
[`assert_simple_object`](https://github.com/simplibs/simplibs-object/blob/main/docs/testing/README_OBJECT_TESTING.md) ·
[`assert_simple_mixin`](https://github.com/simplibs/simplibs-object/blob/main/docs/testing/README_MIXIN_TESTING.md) ·
[`bulk_test`](https://github.com/simplibs/simplibs-object/blob/main/docs/testing/README_BULK_TEST.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_round_trip`

* **Tests:** that a value of a serializable type survives the trip out and back unchanged: `serialize` gives valid JSON-compatible data, gives the same
  data every time, `deserialize(serialize(value))` equals the value, and, by default, the same through JSON text. If `serialize` fails, the later
  checks are skipped.
* **Use when:** every type a library registers with `register_type`, and every dataclass declared with aliases or exclusions.
* **Confirmed by:** the code and the README of the tool.
* **A different shape:** no `deep_check`; it has `strict` (as for `deserialize`). Every subtest name starts with `[annotation]` (or with `intro`), so two calls in one test stay apart.
  With `verbose=False` `subtests` may be `None` and the first failed check raises at once.

```python
def test_points(subtests) -> None:
    assert_round_trip(subtests, [Point(1, 2)], list[Point])
```

Watch for:

* **`annotation`** is what to build on the way back; it defaults to `type(value)`, so give it for `list[Point]` and `dict[str, int | None]`.
* **`compare=`** for a type without `__eq__`; `check_json=False` when only the structure matters.
* **A registered type needs its handlers undone**: register in a fixture and call `unregister_type` after `yield`
  ([recipes](section_testing_recipes.md#environment-and-global-state)).

[README of the tool](https://github.com/simplibs/simplibs-serialize/blob/main/docs/README_SERIALIZE_TESTING.md)

[▲ Back to top](#-table-of-contents)

---

## Blades and atomic asserts

The big tools are facades over small asserts. The small ones are described with the tool they belong to: [the six checks of the rule contract](#assert_rule_contract), [the blades of an action](#assert_action-and-assert_action_alias), [the three blades of a profile](#assert_profile) and [the object family](#the-object-family). What is left here are the atomic asserts and the helpers of the exception toolkit, the layer under `assert_exception_class` and [`assert_exception_function`](../README_GUIDE_TESTS_EXCEPTION_FUNCTION.md).

The rule of thumb: **reach for the facade.** An atomic assert alone is for fixing one failing phase, or for a case the facade cannot express. They all take the same `subtests`, `verbose` and `intro` as the facade.

| Assert | Checks | Call it alone when |
|---|---|---|
| `assert_class_inheritance` | the class derives from `BaseException`, `SimpleExceptionData` and the `expected_parents` | while fixing a broken hierarchy; otherwise it is the gate of `assert_exception_class` |
| `assert_class_defaults` | a parameterless instance carries the defaults declared in the class body | while fixing that phase |
| `assert_class_constructor` | the constructor accepts and stores all twelve fields (`message`, `value`, `label`, `expected`, `problem`, `context`, `how_to_fix`, `error_name`, `exception`, `get_location`, `skip_locations`, `oneline`) | while fixing that phase; `deep_check=False` skips it in the facade |
| `assert_class_interface` | `str`, `repr`, `to_dict`, `to_debug_dict` and `to_json` exist and return the right types | while fixing that phase; `deep_check=False` skips it in the facade |
| `assert_exception_fields` | chosen fields of an exception instance; by *containing* the text, with `startswith=True` by prefix, with `exact_match=True` by equality | **often**: on the instance that `assert_exception_class` or `assert_function_raises` returns, to pin one more field than the contract does |
| `assert_function_callable` | the target is callable | rarely; it is the first step of `assert_exception_function` |
| `assert_function_raises` | calling the function with `invalid_params` raises (the expected type, when given), and it returns the caught exception; a call that raises nothing is reported at once | when you want the raising check without the field checks |
| `assert_function_valid_input` | calling the function with `valid_params` completes without an exception | when a function has only a happy path to prove |

And three helpers, imported from `simplibs.exception.testing.tools`:

| Helper | What it is | Use when |
|---|---|---|
| `Kwargs(...)` | an immutable mapping that says "these are keyword arguments", so a dict is not taken for one positional value | in `valid_params` / `invalid_params` whenever the function takes keywords; a trailing `Kwargs` after positional arguments is expanded |
| `FuncCase(...)` | a declarative scenario: `func`, `exception_type`, `invalid_params`, optional `valid_params` and the expected fields; `.run_test(subtests, …)` runs it through `assert_exception_function` | with `exceptions_bulk_test`; our convention is one plain test per raiser, so only there |
| `maybe_subtest(subtests, name=…, verbose=…)` | a context manager: a real subtest with `verbose=True`, a plain pass-through with `False` | in any assert of your own that should have the same `verbose` switch as the others |

[README of the class asserts](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/asserts/README_ASSERTS_CLASS.md) ·
[of the function asserts](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/asserts/README_ASSERTS_FUNCTIONS.md) ·
[of the field assert](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/asserts/README_ASSERTS_FIELDS.md) ·
[`Kwargs`](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/tools/README_KWARGS.md) ·
[`FuncCase`](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/tools/README_FUNC_CASE.md) ·
[`maybe_subtest`](https://github.com/simplibs/simplibs-exception/blob/main/docs/testing/tools/README_MAYBE_SUBSET.md)

[▲ Back to top](#-table-of-contents)

---

## Open questions

* **Data names are not one family.** `valid_params`, `valid_values`, `valid_value`, `matches`: four spellings of "valid input". Left as is; the table in
  [Where the tools differ](#where-the-tools-differ) is the map.
* **Constructor guard defaults differ** (`ParamError` for rules, `ValidationError` for actions). Either may be right; it is a trap, not a rule.
* **A mistake in the call is reported five ways:** `ValueError` (actions, for contradictory options), `AssertionError` (rules, profile, `exceptions_bulk_test`, and actions for a non-`Action`), `TypeError` (regex),
  a failed test (`Failed`, the object tools) and not at all (type contract, validate wrapper, round trip). The last column of [Where the tools differ](#where-the-tools-differ) is the map; unifying it is a decision for the libraries, not for the guide.
* **`intro` does not mean the same everywhere:** it is put *before* the generated prefix in `assert_action` and `assert_validate_wrapper`, and it *replaces* it in
  `assert_rule_contract`, `assert_pattern` and `assert_round_trip`. In the object tools it is joined straight to the sub-prefix (`{intro}{subintro}…`), and `bulk_test` builds it as `object_Name::`. Harmless while we leave it alone; it matters for the second call of one tool in one test.
* **Known limits of the object tools** (open in the libraries, so the guide describes them as they are): `assert_validate_method` takes `None` to mean "no valid
  value", so it cannot test a method for which `None` is valid; the type of `InnerValue` in `test_immutability` is misleading; and there are two different
  `assert_class_inheritance` (in `exception` and in `object`), so importing both under one name silently keeps the last.
* **A guide for building a new testing tool** (the shared contract above is its beginning, `maybe_subtest` its building block) is still missing; every tool of this catalog has a README of its own.

[▲ Back to top](#-table-of-contents)
