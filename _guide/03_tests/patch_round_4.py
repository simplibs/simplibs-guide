from pathlib import Path


ROOT = Path(__file__).resolve().parent
HUB = ROOT / "readmes" / "README_GUIDE_TESTS.md"
TOOLS = ROOT / "readmes" / "section_testing_tools.md"


HUB_REPLACEMENTS = [
    ("Status: 🟡 **round 3 of 5**", "Status: 🟡 **round 4 of 5**"),
    (
        "summary tests, the public API test, the architecture test | ⏳ round 4 |",
        "summary tests, the public API test, the architecture test | ✅ |",
    ),
    (
        "**no docstring** on a test.",
        "**no docstring** on a test and none at the top of a test module (the file name says it).",
    ),
    (
        "(fixtures such as `tmp_path` and `subtests` may stay untyped)",
        "(`subtests` is annotated `Any`, never `pytest.Item`; other fixtures such as `tmp_path` may stay untyped)",
    ),
    (
        "`text` puts a\n  docstring on every test.",
        "`text`, `regex`, `types` and `validate` put a\n  docstring on every test, `regex` and `types` leave out `verbose=False`, and `types` annotates `subtests` as `pytest.Item`.",
    ),
    (
        "* **How the tests of the testing tools themselves are written** (a recorder in place of the `subtests` fixture,\n"
        "  plus one test with the real fixture) is to be described in round 4.\n",
        "",
    ),
]


TOOLS_REPLACEMENTS = [
    (
        "Status: 🟡 **round 3**. The tools are described from their code and READMEs; the three tools marked *not seen in a suite* were read from their README only.",
        "Status: 🟡 **round 4**. Described from their code, READMEs and real tests; a tool marked *unused so far* has no test in the material.",
    ),
    (
        "| `exceptions_bulk_test` | a list of items | per item | **`False`** (opposite of the function tool) |",
        "| `exceptions_bulk_test` | a list of items | per item | **`False`** (opposite of the function tool) |\n"
        "| `assert_round_trip` | `value` (+ `annotation`) | n/a | no such option, and no `verbose` either |",
    ),
    (
        "* **An async action called synchronously must refuse**; the code checks it, the tool's README does not say so.",
        "* **An async action called synchronously must refuse**; the code checks it, the tool's README does not say so.\n"
        "* **A preset chain** (an instance, not a class) is checked with `deep_check=False`, because there is no class to construct.",
    ),
    (
        "can be called on its own.",
        "can be called on its own.\n\n"
        "In `simplibs-types` a type with several rules passes **`expected_error_name` as a list**, one name per invalid value, and a comment on each value says which rule fails:\n\n"
        "```python\n"
        "invalid_values=[\n"
        "    [],      # fails on NOT_EMPTY\n"
        "    [1, 1],  # fails on ALL_UNIQUE\n"
        "],\n"
        "expected_error_name=[\"NOT_EMPTY_ERROR\", \"ALL_UNIQUE_ERROR\"],\n"
        "```\n\n"
        "A parametrized type is built inside the test (`two_item_list = list_length(2)`).",
    ),
    (
        "assert_validate_wrapper(\n"
        "    subtests,\n"
        "    validate_func=validate_string,\n"
        "    rule_factory=string_rule,\n"
        "    valid_value=\"hello\",\n"
        "    invalid_value=\"\",\n"
        "    sample_params={\"min_length\": 1},\n"
        "    verbose=False,\n"
        ")",
        "def test_validate_int_contract(subtests) -> None:\n"
        "    assert_validate_wrapper(\n"
        "        subtests,\n"
        "        validate_func=validate_int,\n"
        "        rule_factory=integer_rule,\n"
        "        valid_value=10,\n"
        "        invalid_value=\"10_as_string\",\n"
        "        sample_params={\"greater_than\": 0, \"divisible_by\": 2},\n"
        "        verbose=False,\n"
        "    )",
    ),
    (
        "*Not seen in a suite; read from the README.*\n\n"
        "[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_TESTING_ASSERTS_VALIDATE_WRAPPER.md)",
        "One such test per `validate_*` function in `simplibs-validate`. `sample_params` are keyword arguments for the factory, chosen so that `valid_value` passes with them.\n\n"
        "[README of the tool](https://github.com/simplibs/simplibs-validate/blob/main/docs/testing/README_TESTING_ASSERTS_VALIDATE_WRAPPER.md)",
    ),
    (
        "Watch for: **it is not imported by `simplibs.regex`**, import it from `simplibs.regex.testing`; `subtests` may be `None` when `verbose=False`.\n"
        "*Not seen in a suite; the regex tests were not part of the material.*",
        "Watch for: import it from `simplibs.regex.testing`, it is not exported by `simplibs.regex`. **`flags=`** (a `frozenset` of `Flag`) tests a term under flags; "
        "**`matches=[\"\"]`** is how a zero-width anchor is asserted. A folder of presets is one table and one parametrized test, with plain behavior tests beside it "
        "([recipes](section_testing_recipes.md#beside-the-tool-the-tests-that-go-next-to-a-contract)).",
    ),
]


def replace_section(text: str, heading: str, new_body: str) -> str:
    if text.count(heading) != 1:
        raise ValueError(f"Expected exactly one heading: {heading!r}")
    start = text.index(heading)
    end = text.index("\n---\n", start)
    return text[:start] + new_body + text[end:]


EXCEPTION_CLASS_SECTION = """## `assert_exception_class` and `exceptions_bulk_test`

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

[▲ Back to top](#-table-of-contents)"""


PROFILE_SECTION = """## `assert_profile`

* **Tests:** a `Profile` of `simplibs-extractor` from data (key, output name, format, which files it takes, what its steps do to a text).
  *Unused so far* outside its own tests, and the tool has no README yet; a card is added when a profile test exists.

[▲ Back to top](#-table-of-contents)"""


ROUND_TRIP_SECTION = """## `assert_round_trip`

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

[▲ Back to top](#-table-of-contents)"""


def patch(path: Path, replacements: list[tuple[str, str]], sections: list[tuple[str, str]] | None = None) -> None:
    text = path.read_text(encoding="utf-8")

    for old, new in replacements:
        if text.count(old) != 1:
            raise ValueError(f"Expected exactly one match in {path.name} for: {old[:70]!r}")
        text = text.replace(old, new)

    for heading, body in sections or []:
        text = replace_section(text, heading, body)

    path.write_text(text, encoding="utf-8", newline="\n")
    print(f"Patched: {path.relative_to(ROOT)}")


def main() -> None:
    patch(HUB, HUB_REPLACEMENTS)

    toc_old = "* [Not yet in the guide](#not-yet-in-the-guide)"
    toc_new = "* [`assert_round_trip`](#assert_round_trip)"
    text = TOOLS.read_text(encoding="utf-8")
    if text.count(toc_old) != 1:
        raise ValueError("Table of contents line for 'Not yet in the guide' not found.")
    TOOLS.write_text(text.replace(toc_old, toc_new), encoding="utf-8", newline="\n")

    patch(
        TOOLS,
        TOOLS_REPLACEMENTS,
        sections=[
            ("## `assert_exception_class` and `exceptions_bulk_test`", EXCEPTION_CLASS_SECTION),
            ("## `assert_profile`", PROFILE_SECTION),
            ("## Not yet in the guide", ROUND_TRIP_SECTION),
        ],
    )


if __name__ == "__main__":
    main()
