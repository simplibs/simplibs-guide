# 🏷️ `guide/logic/derive_library_names` — The Three Shapes of a Name

**One folder name in, three spellings of the library's name out.**

A library of the system has one name, and the files need it in three shapes: `extractor-html` for PyPI and the
READMEs, `extractor_html` for the import, `EXTRACTOR_HTML` for the error names and the helper READMEs. The
`derive_library_names` package holds the one function that makes the three from the name of the library folder, and refuses a
name that the rules of the name do not allow.

```python
from simplibs.guide import derive_name_tokens

derive_name_tokens("simplibs-extractor-html")
# -> {'NAME': 'extractor-html', 'IMPORT': 'extractor_html', 'UPPER': 'EXTRACTOR_HTML'}
```

The result is the set of tokens that the [scaffold](README_GUIDE_SCAFFOLD_LIBRARY.md) pours into the templates (`NAME`, `IMPORT` and
`UPPER`, each written between two `@@` signs in a template).

## A note on where the name comes from

The name of a library is **always the name of its folder** (`simplibs-<name>`); no command takes it as a second
argument. *Why:* a name typed twice can differ, a folder cannot. A folder with another name is most often a
folder opened in the wrong place, and the error says so.

## A note on the rules

The rules of the name (lowercase letters, digits and single hyphens; begins with a letter; no underscore, no dot;
the import name is not a Python keyword) are written with their reasons in
[chapter 2 of the structure guide](../../structure/README_GUIDE_STRUCTURE.md#2-names-one-name-three-shapes).
This package only applies them and does not repeat the reasons.

---

## 🧭 Table of Contents

* [`derive_name_tokens`](#derive_name_tokens)
* [Why it is built this way](#why-it-is-built-this-way)
* [Errors of this package](#errors-of-this-package)

[⬅️ Back to main README](../../../README.md#-logicderive_library_names--the-shapes-of-a-name)

---

### `derive_name_tokens`

Turns the name of a library folder into the three shapes of its name.

**Parameters:**
* `folder_name` (*str*): The name of the folder, `simplibs-<name>`, for example `simplibs-extractor-html`.

**Returns:**
* `dict[str, str]`: Always the three keys `NAME`, `IMPORT` and `UPPER`: the name after the prefix, the same with
  hyphens turned into underscores, and that in upper case.

**Raises:**
* `GuideError` (`GUIDE_NAMES_MISSING_PREFIX_ERROR`): The value is not a text, or does not start with `simplibs-`.
* `GuideError` (`GUIDE_NAMES_INVALID_NAME_ERROR`): The part after the prefix breaks the rules of the name.
* `GuideError` (`GUIDE_NAMES_KEYWORD_NAME_ERROR`): The import name is a Python keyword.

**Example usage:**
```python
derive_name_tokens("simplibs-text")
# -> {'NAME': 'text', 'IMPORT': 'text', 'UPPER': 'TEXT'}
derive_name_tokens("extractor-html")               # -> raises: the prefix `simplibs-` is missing
derive_name_tokens(42)                             # -> raises: not a text counts as a missing prefix
derive_name_tokens("simplibs-Extractor")           # -> raises: an upper-case letter
derive_name_tokens("simplibs-a_b")                 # -> raises: an underscore in the name
derive_name_tokens("simplibs-3d")                  # -> raises: the name does not begin with a letter
derive_name_tokens("simplibs-async")               # -> raises: `simplibs.async` cannot be imported
```

**Under the hood:**
```python
# 1. A name that follows every rule needs no more checking; the detailed checks run only after it failed
is_text = isinstance(folder_name, str)
name = folder_name[len(LIBRARY_PREFIX):] if is_text else ""
if not (
    is_text
    and folder_name.startswith(LIBRARY_PREFIX)
    and NAME_PATTERN.fullmatch(name)
    and not keyword.iskeyword(name.replace("-", "_"))
):
    validate_library_folder_name(folder_name)

# 2. The three shapes of the one name
import_name = name.replace("-", "_")
return {"NAME": name, "IMPORT": import_name, "UPPER": import_name.upper()}
```

> 💡 Only the **folder name** is checked, not the folder: nothing is read from the disk and nothing is created.

[▲ Back to top](#-table-of-contents)

---

### Why it is built this way

* **A fast path, then the reasons.** The chain of conditions in step 1 is the whole check of a good name. A bad
  name falls through to `validate_library_folder_name`, which says which rule it broke, so the cost of the message
  is paid only on an error.
* **The rules are reported in the order a person fixes them.** The prefix first, then the shape, then the keyword;
  the first failure is raised.
* **`fullmatch`, never `match`.** With `$` a name that ends with a newline would pass.
* **A value that is not a text is a missing prefix.** Nothing in it starts with `simplibs-`; `is_text` also keeps
  the `TypeError` of a slice away, and the error shows what was given.
* **A `dict`, not a class.** The tokens go to the templates by their names, and a `dict` is exactly
  that; a class would only carry the same three words.

The check that runs after the fast path failed:

```python
# 1. The prefix
if not isinstance(folder_name, str) or not folder_name.startswith(LIBRARY_PREFIX):
    _raise_missing_prefix_error(folder_name)

# 2. The shape of the name after the prefix
name = folder_name[len(LIBRARY_PREFIX):]
if not NAME_PATTERN.fullmatch(name):
    _raise_invalid_name_error(name)

# 3. The import name must not be a keyword
import_name = name.replace("-", "_")
if keyword.iskeyword(import_name):
    _raise_keyword_name_error(name, import_name)
```

The two constants it uses:

| Constant | Value | Meaning |
|---|---|---|
| `LIBRARY_PREFIX` | `"simplibs-"` | the start of the name of every library folder |
| `NAME_PATTERN` | `[a-z][a-z0-9]*(?:-[a-z0-9]+)*` | begins with a letter; words of lowercase letters and digits, joined by single hyphens |

[▲ Back to top](#-table-of-contents)

---

### Errors of this package

Every error is a [`GuideError`](../README_GUIDE_EXCEPTIONS.md); the name starts with `GUIDE_`.

| Error name | Raised by | When |
|---|---|---|
| `GUIDE_NAMES_MISSING_PREFIX_ERROR` | `derive_name_tokens` | the value is not a text, or does not start with `simplibs-` |
| `GUIDE_NAMES_INVALID_NAME_ERROR` | `derive_name_tokens` | the part after the prefix is empty or breaks the rules of the name |
| `GUIDE_NAMES_KEYWORD_NAME_ERROR` | `derive_name_tokens` | the import name is a Python keyword |

[▲ Back to top](#-table-of-contents)

---

[⬅️ Back to main README](../../../README.md#-logicderive_library_names--the-shapes-of-a-name)
