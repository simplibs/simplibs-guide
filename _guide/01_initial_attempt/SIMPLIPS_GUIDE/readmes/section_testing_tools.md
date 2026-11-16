## Testing tools of other simplibs libraries

Several libraries ship tools for testing the kind of code they define. For that kind of code they are
the **first choice**: one declarative call replaces dozens of hand-written `assert`s. This guide does not
repeat their parameters; the README of each tool is the single source. It adds which tool to reach for,
the contract the tools share and the rules for using them.

### Which tool for which code

| Code under test | Tool | Package | Used | Described in |
|---|---|---|---|---|
| A function that raises a card: a **validation raiser**, a validator | `assert_exception_function` | `simplibs.exception.testing` | every day | `README_FUNCTION` |
| An **exception class** | `assert_exception_class` | `simplibs.exception.testing` | library code, and anyone defining exceptions | `README_CLASS` |
| Many raisers and classes of one subsystem in **one test** | `exceptions_bulk_test` with `FuncCase` (and `Kwargs`) | `simplibs.exception.testing` | library code | `README_BULK_TEST`, `README_FUNC_CASE`, `README_KWARGS` |
| A **`Rule`** subclass | `assert_rule_contract` | `simplibs.rules.testing` | library code, and anyone writing rules | `README_TESTING_ASSERTS_RULE_CONTRACT` |
| A **validated type** (`validated_type(...)`), and the type as a `@validate_call` annotation | `assert_type_contract`, `assert_type_validate_call_integration` | `simplibs.validate.testing` | library code, and anyone defining types | `README_ASSERTS_TYPE_CONTRACT`, `README_ASSERTS_TYPE_VALIDATE_CALL_INTEGRATION` |
| A `validate_*` wrapper and the `*_rule` factory it wraps | `assert_validate_wrapper` | `simplibs.validate.testing` | library code | `README_ASSERTS_VALIDATE_WARPER` |
| An **`Action`**, sync or async | `assert_action` | `simplibs.actions.testing` | library code, and anyone writing actions | `README_TESTING_ASSERT_ACTION` |
| An **alias** of an action | `assert_action_alias` | `simplibs.actions.testing` | library code | `README_TESTING_ASSERT_ACTION_ALIAS` |
| A **regex term** | `assert_pattern` | `simplibs.regex.testing` | library code, and libraries built on it (`simplibs-patterns`) | `README_REGEX_TESTING` |
| A `SimpleConstant` / `SimpleObject`, a mixin, or a batch of both | `assert_simple_object`, `assert_simple_mixin`, `bulk_test` with `ObjectCase` / `MixinCase` | `simplibs.object.testing` | library code, and anyone building on it | `README_TESTING_OVERVIEW`, `README_OBJECT_TESTING`, `README_MIXIN_TESTING` |

The helpers behind them, `maybe_subtest` and `Kwargs`, are in `simplibs.exception.testing.tools`; the
`UNSET` sentinel is from `simplibs-sentinels`. The table lists the tools seen so far: **add a row for
every new one.**

### The contract the tools share

Knowing it, a call to any tool can be written before its README is read.

* **A facade over small asserts.** The main function runs single-purpose sub-asserts in a fixed order
  (shallow first, then optional, then deep); each sub-assert can also be called alone.
* **`subtests` comes first, the options are keyword-only.**
* **`verbose=True`** makes every check its own subtest, so one report shows everything wrong;
  **`verbose=False`** creates no subtests and the first failure raises. `intro` prefixes the subtest names.
* **`deep_check`** (default `True` in most tools) switches the exhaustive checks; `False` is a quick smoke test.
* **`UNSET` means "do not check this"**; `None` is a value that can be checked.
* **The tool returns what it built or caught** (the exception, the instance) for further asserts.
* **Guard clauses.** When a step that later steps build on fails, the tool stops with one clear
  message instead of a cascade.
* **What is mechanical is automatic; what is business logic you supply.** `assert_rule_contract`
  cannot know the wording of one message, `assert_action` cannot know what an input should produce:
  you pass `expected_outputs` or write an assert beside the call.

### Rules for using them

* **The tool first,** then hand-written asserts for what it cannot know, written beside it.
* **Do not test the same thing twice.** A raiser checked by `assert_exception_function` needs no card
  checks in its callers ([Testing validation raisers](#testing-validation-raisers)).
* **The `subtests` fixture is built into pytest since 9.0.** Some READMEs still mention the
  `pytest-subtests` plugin; the `dev` extra declares `pytest>=9.0`.
* **Text fields are compared by substring by default**; `exact_match=True` and `startswith=True` tighten it.
* **Keyword arguments of the function under test go into `Kwargs(...)`.** A plain `dict` is passed as one value.

[▲ Back to top](#-table-of-contents)

---

