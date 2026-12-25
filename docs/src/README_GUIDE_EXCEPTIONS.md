# 🚨 `guide/exceptions` — The One Error That Advises

**One class for every failure of the library, with a message that says what to do next.**

Every failure of `simplibs-guide` is a `GuideError`. It carries the code of the error, what happened, the value that
failed, what was expected and the steps that help. The commands print its text as it is and turn it into the exit
code `1`; a test compares the parts and not the sentence. The package holds the one class, and
[the table of all 26 errors](#all-the-errors-of-the-library) lies below it.

```python
from simplibs.guide import GuideError, derive_name_tokens

try:
    derive_name_tokens("text")
except GuideError as error:
    error.error_name
# -> 'GUIDE_NAMES_MISSING_PREFIX_ERROR'
```

## A note on why it is its own class

`simplibs-guide` stands at level 00 and has no dependency, so it cannot raise through the error card of
`simplibs-exception`. The message keeps the same idea (what happened, the value, what was expected, how to fix it) as
plain text. The parts also stay as attributes, so a test checks `error.error_name` and not a sentence.

## A note on why there are no subclasses

A command only needs to know that the library failed and to print why. The code in `error_name` tells the cases
apart, and a caller who wants one case compares that code.

---

## 🧭 Table of Contents

* [`GuideError`](#guideerror)
* [All the errors of the library](#all-the-errors-of-the-library)

[⬅️ Back to main README](../../README.md#️-exceptions)

---

### `GuideError`

The error of `simplibs-guide`: a plain message that says what happened and what to do next. A subclass of
`Exception`.

**Parameters:**
* `error_name` (*str*): The code of the error, `UPPER_SNAKE_CASE`, such as `GUIDE_NAMES_INVALID_NAME_ERROR`.
* `what` (*str*): One sentence: what happened.
* `value` (*object*, keyword-only, default `None`): The value that failed; `None` when there is none to show.
* `expected` (*str | None*, keyword-only, default `None`): What was expected.
* `how_to_fix` (*tuple[str, ...]*, keyword-only, default `()`): Steps that help, one sentence each.

**Attributes:** the same five, kept as they were given.

| Attribute | Type | Role |
|---|---|---|
| `error_name` | `str` | The code of the error, one token, easy to search. |
| `what` | `str` | What happened, in one sentence. |
| `value` | `object` | The value that failed, or `None`. |
| `expected` | `str \| None` | What was expected. |
| `how_to_fix` | `tuple[str, ...]` | Steps that help. |

**The text of the message.** The first line holds the code and what happened. Then only the parts that were filled
follow, one per line and indented; the steps are a list. The value is written with `repr`, so the quotes show an
empty text, a space at the end and a path with a space, which a plain `print` would hide.

```text
GUIDE_NAMES_MISSING_PREFIX_ERROR: The name of the library folder does not start with `simplibs-`.
  value:      'text'
  expected:   `simplibs-<name>`, for example `simplibs-extractor-html`
  how to fix:
    - Rename the folder to `simplibs-<name>`.
    - Run the command in that folder: the name of a library is always the name of its folder.
```

**Example usage:**
```python
error = GuideError("GUIDE_DEMO_ERROR", "Something failed.", value="x", expected="y", how_to_fix=("Do this.",))
str(error)
# -> "GUIDE_DEMO_ERROR: Something failed.\n  value:      'x'\n  expected:   y\n  how to fix:\n    - Do this."
str(GuideError("GUIDE_DEMO_ERROR", "Something failed."))       # -> 'GUIDE_DEMO_ERROR: Something failed.'
error.how_to_fix                                               # -> ('Do this.',)
isinstance(error, Exception)                                   # -> True
```

**Under the hood:** the constructor, and the function that puts the parts together.

```python
# 1. The parts stay on the error, so that a test can compare them
self.error_name = error_name
self.what = what
self.value = value
self.expected = expected
self.how_to_fix = how_to_fix

# 2. The text is made once, from the parts
super().__init__(build_error_message(error_name, what, value, expected, how_to_fix))
```

```python
# 1. The first line: the code and what happened
lines = [f"{error_name}: {what}"]

# 2. The value and what was expected, when there are any
if value is not None:
    lines.append(f"  value:      {value!r}")
if expected:
    lines.append(f"  expected:   {expected}")

# 3. The steps that help
if how_to_fix:
    lines.append("  how to fix:")
    lines.extend(f"    - {step}" for step in how_to_fix)

return "\n".join(lines)
```

> 💡 Only `error_name` and `what` are required. A message that has no value, no expectation and no steps is one line.

[▲ Back to top](#-table-of-contents)

---

### All the errors of the library

Every name is `GUIDE_`, the package it belongs to, what happened, and `_ERROR`. Each one is raised by a function of one package, **before
anything is written** (except the two failures of the disk). The package column links to the table of that package,
where the rest of its elements are described.

| Error name | Package | Raised by | When |
|---|---|---|---|
| `GUIDE_ARCHIVE_FOLDER_MISSING_ERROR` | [archive_library](logic/README_GUIDE_ARCHIVE_LIBRARY.md#errors-of-this-package) | `archive_folder` | the folder to pack does not exist or is not a folder |
| `GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR` | [archive_library](logic/README_GUIDE_ARCHIVE_LIBRARY.md#errors-of-this-package) | `archive_folder` | the path of the zip to write is a folder |
| `GUIDE_BATCH_MISSING_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `create_files` | the batch file does not exist |
| `GUIDE_BATCH_UNREADABLE_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `create_files` | the batch file cannot be read, or is not UTF-8 |
| `GUIDE_BATCH_EMPTY_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `plan_batch` | the text has no marker line, so it holds no file |
| `GUIDE_BATCH_PATH_INVALID_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `plan_batch`, `write_batch` | a path cannot be used: it leaves the folder, names no file, or clashes with the disk |
| `GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `plan_batch` | a path does not start in an allowed folder |
| `GUIDE_BATCH_DUPLICATE_PATH_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `plan_batch` | one path is listed twice |
| `GUIDE_BATCH_WRITE_FAILED_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `write_batch`, `create_batch`, `create_bare_batch` | the disk does not let the files or the batch be written |
| `GUIDE_BATCH_FOLDER_MISSING_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `create_batch`, `create_bare_batch` | the folder to pack does not exist or is not a folder |
| `GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `create_batch`, `create_bare_batch` | the path of the batch to write is a folder |
| `GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `create_batch`, `create_bare_batch` | the depth is below zero |
| `GUIDE_BATCH_NOTHING_TO_PACK_ERROR` | [pack_and_unpack_batches](logic/README_GUIDE_PACK_AND_UNPACK_BATCHES.md#errors-of-this-package) | `create_batch`, `create_bare_batch` | no file is left to pack (a real run; a preview never raises it) |
| `GUIDE_CHECK_FOLDER_MISSING_ERROR` | [check_library](logic/README_GUIDE_CHECK_LIBRARY.md#errors-of-this-package) | `check_library` | the folder to check does not exist or is not a folder |
| `GUIDE_CHECK_IGNORE_INVALID_ERROR` | [check_library](logic/README_GUIDE_CHECK_LIBRARY.md#errors-of-this-package) | `check_library` | the rules of `[tool.simplibs-guide.check]` in `pyproject.toml` are not valid |
| `GUIDE_MANIFEST_MISSING_ERROR` | manifest (internal) | `load_manifest` | `MANIFEST.toml` of the templates does not exist |
| `GUIDE_MANIFEST_UNREADABLE_ERROR` | manifest (internal) | `load_manifest` | `MANIFEST.toml` cannot be read: it is not UTF-8 or not valid TOML |
| `GUIDE_MANIFEST_ENTRY_ERROR` | manifest (internal) | `load_manifest` | `MANIFEST.toml` breaks a rule; the message names the entry and the rule |
| `GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR` | manifest (internal) | `load_manifest` | a template that `MANIFEST.toml` lists is not in the package |
| `GUIDE_NAMES_MISSING_PREFIX_ERROR` | [derive_library_names](logic/README_GUIDE_DERIVE_LIBRARY_NAMES.md#errors-of-this-package) | `derive_name_tokens` | the value is not a text, or does not start with `simplibs-` |
| `GUIDE_NAMES_INVALID_NAME_ERROR` | [derive_library_names](logic/README_GUIDE_DERIVE_LIBRARY_NAMES.md#errors-of-this-package) | `derive_name_tokens` | the part after the prefix is empty or breaks the rules of the name |
| `GUIDE_NAMES_KEYWORD_NAME_ERROR` | [derive_library_names](logic/README_GUIDE_DERIVE_LIBRARY_NAMES.md#errors-of-this-package) | `derive_name_tokens` | the import name is a Python keyword |
| `GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR` | [scaffold_library](logic/README_GUIDE_SCAFFOLD_LIBRARY.md#errors-of-this-package) | `plan_scaffold` | a template or a target uses a token that is not on the list |
| `GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR` | [scaffold_library](logic/README_GUIDE_SCAFFOLD_LIBRARY.md#errors-of-this-package) | `plan_scaffold` | the template of the token `ABOUT` does not exist |
| `GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR` | [scaffold_library](logic/README_GUIDE_SCAFFOLD_LIBRARY.md#errors-of-this-package) | `write_scaffold` | a path of the plan clashes with something on the disk |
| `GUIDE_SCAFFOLD_WRITE_FAILED_ERROR` | [scaffold_library](logic/README_GUIDE_SCAFFOLD_LIBRARY.md#errors-of-this-package) | `write_scaffold` | the disk does not let the library be written |

> 💡 The package `manifest` is not exported and has no README of its own, so its four errors are described only here.
> They come through `plan_scaffold`, and so through `check_library` and the command `new` too.

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../README.md#️-exceptions)
