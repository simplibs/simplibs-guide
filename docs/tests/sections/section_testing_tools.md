# 🧪 Testing tools: the catalog

Status: 🟡 **in use**. Described from their code, READMEs and real tests; a tool marked *unused so far* has no test in the material.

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
* [Open questions](#open-questions)

[⬅️ Back to README_GUIDE_TESTS](../README_GUIDE_TESTS.md)

---

## The shared contract

The tools are built the same way, so once you know one you can read the rest:

* **A facade over small asserts.** One call runs a fixed sequence of focused checks; the first failing check stops it.
* **`subtests` first, everything else by keyword.** The options are keyword-only.
* **`verbose` and `intro`.** `verbose=False` is our default ([C3](../README_GUIDE_TESTS.md#the-conventions)); `intro` prefixes the subtest
  names and is left alone in our tests, the tool derives a readable prefix itself (the rule's or action's class name,
  the profile's key).
* **`UNSET` or `None` means "do not check this".** Where a field is not passed, nothing about it is asserted.
* **`deep_check`** (default `True` in most of them) adds the checks that need construction or reflection.
* **The tool pins the generic contract; a focused test sits beside it.** The wording of one particular card, an
  edge case of one value, a real file: these are separate tests next to the call, never folded into it.

[▲ Back to top](#-table-of-contents)

---

## Where the tools differ

The differences that cause mistakes when you move from one tool to another:

| Tool | Cases are passed as | Constructor guard expects | `deep_check` default |
|---|---|---|---|
| `assert_exception_function` | `valid_params` / `invalid_params` (a `tuple` or `Kwargs`) | n/a | `True` |
| `assert_rule_contract` | `valid_values` / `invalid_values` | `ParamError` | `True` |
| `assert_action` | `valid_values` + `expected_outputs`, `invalid_values` | `ValidationError` (parameter `construction_exception_type`) | `True` |
| `assert_type_contract` | `valid_values` / `invalid_values` | delegates to the rule contract | n/a |
| `assert_validate_wrapper` | **one** `valid_value` and **one** `invalid_value` | n/a | no such option |
| `assert_pattern` | `matches` / `non_matches` / `finds` | n/a | no such option |
| `exceptions_bulk_test` | a list of items | per item | **`False`** (opposite of the function tool) |
| `assert_round_trip` | `value` (+ `annotation`) | n/a | no such option, and no `verbose` either |

Never rely on a default when moving between tools; pass what you mean.

[▲ Back to top](#-table-of-contents)

---

## `assert_rule_contract`

* **Tests:** a `Rule` **class** (a subclass of `Rule`). Six checks in a fixed order: the boolean contract (`is_valid()` and `__call__`), the
  `validate()` mode matrix, the diagnostic card (`build_exception()`), the `describe()` text, `__slots__`, and, with
  `deep_check`, the constructor's `ParamError` guard.
* **Use when:** every rule. One call per rule replaces most of a hand-written test module.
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
* **The constructor guard** runs only when `rule_factory` and `invalid_init_params` are both given.

[README of the tool](https://github.com/simplibs/simplibs-rules/blob/main/docs/testing/README_TESTING_ASSERTS_RULE_CONTRACT.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_action` and `assert_action_alias`

* **Tests:** an `Action` instance, sync or `async def`: every valid input gives the expected output, every invalid input raises,
  the declared input and output types, and, with `deep_check`, the constructor's refusals. The async case needs no extra
  option; it is detected.
* **Use when:** every action. The contract call is always **one function `test_<action>_contract`**.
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
* **An async action called synchronously must refuse**; the code checks it, the tool's README does not say so.
* **A preset chain** (an instance, not a class) is checked with `deep_check=False`, because there is no class to construct.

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
the canonical object (`alias is canonical`) and, with a sample, that it runs to the same result.

[README of `assert_action`](https://github.com/simplibs/simplibs-actions/blob/main/docs/README_TESTING_ASSERT_ACTION.md) ·
[README of `assert_action_alias`](https://github.com/simplibs/simplibs-actions/blob/main/docs/README_TESTING_ASSERT_ACTION_ALIAS.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_type_contract`

* **Tests:** a validated type (`validated_type(...)` or `Annotated[type_, *rules]`). It decomposes the type into its `Rule` tree, hands the
  whole battery to `assert_rule_contract`, and, by default, checks the type inside `@validate_call` through
  `assert_type_validate_call_integration` (every valid value passes untouched, every invalid one raises `ValidationError`).
* **Use when:** every annotation of the library.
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

[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERT_TYPE_CONTRACT.md) ·
[README of the integration probe](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_ASSERT_TYPE_VALIDATE_CALL_INTEGRATION.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_validate_wrapper`

* **Tests:** that a `validate_*` convenience function stays in step with the `*_rule` factory it wraps: every parameter of the
  factory is also on the wrapper, plus the four standard control parameters (`value_name`, `context`, `return_bool`, `return_value`); a valid value is
  accepted and returned with `return_value=True`; an invalid one gives `False` under `return_bool=True` and raises otherwise.
* **Use when:** a library has `validate_*` / `*_rule` pairs. It catches the drift where a parameter is added to one and forgotten on the other.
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

[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_TESTING_ASSERTS_VALIDATE_WRAPPER.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_pattern`

* **Tests:** a `Regex` node: the exact pattern string it renders, the texts that must **fully** match, the texts that must **not**, and, with `finds`,
  what a *search* returns in a longer text (for lookarounds that only make sense in context).
* **Use when:** every preset and every term built on `simplibs-regex`.

```python
def test_digit(subtests) -> None:
    assert_pattern(subtests, DIGIT, "\\d", matches=["5"], non_matches=["a", "55"], verbose=False)
```

Watch for: import it from `simplibs.regex.testing`, it is not exported by `simplibs.regex`. **`flags=`** (a `frozenset` of `Flag`) tests a term under flags; **`matches=[""]`** is how a zero-width anchor is asserted. A folder of presets is one table and one parametrized test, with plain behavior tests beside it ([recipes](section_testing_recipes.md#beside-the-tool-the-tests-that-go-next-to-a-contract)).

[README of the tool](https://github.com/simplibs/simplibs-regex/blob/main/docs/README_REGEX_TESTING.md)

[▲ Back to top](#-table-of-contents)

---

## `assert_exception_class` and `exceptions_bulk_test`

* **`assert_exception_class(subtests, MyError)`** tests a custom exception class: the inheritance hierarchy, the class defaults, the constructor and,
  with `deep_check`, the public API and the serializers. It returns the instance created in the defaults phase.
* **Use when:** a library defines its **own exception classes**. One call, one test per class:

```python
def test_conversion_error_basic_contract(subtests) -> None:
    assert_exception_class(subtests, ConversionError, expected_parents=SimpleError)
```

* **`exceptions_bulk_test`** runs a matrix of classes, `FuncCase` scenarios and validation functions in one test. *Unused so far*; every library tests
  its raisers one by one.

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
* **Beside the call**, three plain tests per profile, short and identical in shape: the profile takes the library's base rule (`CSS_CODE_CLEAN.include is CSS_BASE`), it leaves nothing out (`exclude is None`), and each suffix uses the expected preset (`CSS_CODE_CLEAN.steps[".css"] is CSS_PLAIN_CLEAN`).

[▲ Back to top](#-table-of-contents)
---

## The object family

* **`assert_simple_object(subtests, Class, …)`** tests a `SimpleConstant` / `SimpleObject` blueprint: inheritance, instantiation, values, reactivity,
  mutability, and, with `deep_check`, mixin injection and the internal hooks. Phases: shallow, then the parameters you pass, then deep.
* **`assert_simple_mixin(subtests, Mixin, test_class=…)`** tests one mixin: inheritance, that it attaches, that the slots, attributes and methods it
  promises exist, and the values of the slots.
* **`bulk_test(subtests, items)`** runs a batch of both in one call; an item is a class, a `(class, mixins)` or `(mixin, class)` tuple, or an
  `ObjectCase` / `MixinCase`. An unsupported item **fails at once**.
* **Use when:** a library's types are `SimpleConstant` / `SimpleObject` blueprints or mixins. So far the `logger` is the only library that does.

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

Do not confuse `bulk_test` of the object package with `exceptions_bulk_test`; they are different packages with different items.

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
* **A different shape:** no `verbose`, no `intro`, no `deep_check`; a failing check is a failed subtest with the message of the assertion or the card.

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

## Open questions

* **Data names are not one family.** `valid_params`, `valid_values`, `valid_value`, `matches`: four spellings of "valid input". Left as is; the table in
  [Where the tools differ](#where-the-tools-differ) is the map.
* **Constructor guard defaults differ** (`ParamError` for rules, `ValidationError` for actions). Either may be right; it is a trap, not a rule.
* **`assert_validate_wrapper`** has the oldest shape: no `intro`, no `deep_check`, and it accepts any exception type when checking the failure.
* **A guide for building a new testing tool** (the shared contract above is its beginning) is still missing; every tool of this catalog has a README of its own.

[▲ Back to top](#-table-of-contents)
