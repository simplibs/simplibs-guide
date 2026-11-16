"""Úpravy dokumentace simplibs-extractor 0.2.0.

Spuštění: dej tento soubor do kořene knihovny (vedle složky `docs` a souboru `README.md`) a spusť ho.

Co dělá:
1. U každého souboru zkontroluje, že se každý hledaný text najde PŘESNĚ JEDNOU.
2. Jen když to platí pro celý soubor, provede všechny jeho úpravy a soubor uloží.
3. Když se něco nenajde, soubor nechá beze změny a vypíše, co přesně nesedí.

Skript jde pustit znovu: soubor, který už je upravený, pozná a přeskočí.
"""

from pathlib import Path


ROOT = Path(__file__).resolve().parent


def E(find: str, replace: str) -> tuple[str, str]:
    return find, replace


EDITS: dict[str, list[tuple[str, str]]] = {}

# ======================================================================
# docs/README_EXTRACTOR_ANNOTATIONS.md
# ======================================================================
EDITS["docs/README_EXTRACTOR_ANNOTATIONS.md"] = [
    E('''The **outcome of one file** — it entered the output, it was left out on purpose, or it failed.''',
      '''The **outcome of one file** — it entered the output whole, it entered the output but was not fully processed, it was left out on purpose, or it failed.'''),
    E('''**Accepts:** `"ok"`, `"skipped"`, `"error"`.''',
      '''**Accepts:** `"ok"`, `"partial"`, `"skipped"`, `"error"`.'''),
    E('''The library itself only ever sets one of the three values.''',
      '''The library itself only ever sets one of the four values.'''),
    E('''| `"skipped"` | The file was left out **on purpose** — nothing is wrong.''',
      '''| `"partial"` | The file entered the output, but a step could not process it fully — it **warned**. | a Python source that does not parse: it is in the output as the steps left it |
| `"skipped"` | The file was left out **on purpose** — nothing is wrong.'''),
    E('''**Why three values and not two.**''',
      '''**Why four values and not two.** A `partial` file is in the output, so it fails nothing either.'''),
    E('''"""The outcome of one file: included in the output, left out on purpose, or failed."""''',
      '''"""The outcome of one file: included whole, included but not fully processed, left out on purpose, or failed."""'''),
    E('''return self.fatal is None and not self.error_files and bool(self.ok_files)''',
      '''return self.fatal is None and not self.error_files and bool(self.ok_files or self.partial_files)'''),
]

# FileStatus = Literal[...] je v souboru dvakrát (definice a "under the hood")
FILE_STATUS_OLD = 'FileStatus = Literal["ok", "skipped", "error"]'
FILE_STATUS_NEW = 'FileStatus = Literal["ok", "partial", "skipped", "error"]'

# ======================================================================
# docs/README_EXTRACTOR_DEFINITIONS.md
# ======================================================================
EDITS["docs/README_EXTRACTOR_DEFINITIONS.md"] = [
    E('''| `ok_files`       | `tuple[FileReport, ...]` | The files that entered the output.                                       |''',
      '''| `ok_files`       | `tuple[FileReport, ...]` | The files that entered the output, processed fully.                      |
| `partial_files`  | `tuple[FileReport, ...]` | The files that entered the output, but a step could not process them fully. |'''),
    E('''| `success`        | `bool`                   | `True` if nothing failed and at least one file entered the output.       |''',
      '''| `success`        | `bool`                   | `True` if nothing failed and at least one file entered the output (whole or partial). |'''),
    E('''        return tuple(report for report in self.files if report.status == "ok")
''',
      '''        return tuple(report for report in self.files if report.status == "ok")

    @property
    def partial_files(self) -> tuple[FileReport, ...]:
        return tuple(report for report in self.files if report.status == "partial")
'''),
    E('''return self.fatal is None and not self.error_files and bool(self.ok_files)''',
      '''return self.fatal is None and not self.error_files and bool(self.ok_files or self.partial_files)'''),
    E('''bytes_in=sum(r.bytes_in for r in reports if r.status == "ok"),''',
      '''bytes_in=sum(r.bytes_in for r in reports if r.status in ("ok", "partial")),'''),
    E('''`"ok"`, `"skipped"` or `"error"`.                                     |''',
      '''`"ok"`, `"partial"`, `"skipped"` or `"error"`.                       |'''),
    E('''Why the file was skipped or failed; `None` for `ok`.''',
      '''Why the file was partial, skipped or failed; `None` for `ok`.'''),
    E('''The reasons a file is **not** `ok`:''',
      '''The reasons a file is **not** `ok` (a `"partial"` file is in the output, the others are not):'''),
    E('''| `"skipped"` | `not a text file`                                       | `0`               |''',
      '''| `"partial"` | the text of the warning of the step (`not valid Python 3`) | the file's size |
| `"skipped"` | `not a text file`                                       | `0`               |'''),
]

# ======================================================================
# docs/README_EXTRACTOR_CONSTANTS.md
# ======================================================================
EDITS["docs/README_EXTRACTOR_CONSTANTS.md"] = [
    E('''| `LANGUAGE_BY_SUFFIX`    | the `markdown` renderer                                                                         |''',
      '''| `LANGUAGE_BY_SUFFIX`    | the language registry (it starts as a copy), and through it the `markdown` renderer              |'''),
    E('''| `.css`           | `css`          |           |             |''',
      '''| `.css`           | `css`          | `.mjs`    | `javascript` |
| `.cjs`           | `javascript`   |           |             |'''),
    E('''The renderer first asks this table and, if the suffix is not in it,''',
      '''The renderer first asks the language registry (`get_language`, which starts as a copy of this table) and, if the suffix is not in it,'''),
    E('''**Why read-only.**''',
      '''**Where the languages of add-ons go.** Into the language registry with `register_language`, not here: this table is the built-in starting point and it never changes.

**Why read-only.**'''),
    E('''The only reader is the `markdown` renderer:''',
      '''The registry copies it when the package is imported (`LANGUAGE_REGISTRY = dict(LANGUAGE_BY_SUFFIX)`), and the `markdown` renderer asks the registry:'''),
    E('''language = LANGUAGE_BY_SUFFIX.get(suffix, suffix.lstrip("."))''',
      '''language = get_language(suffix) or suffix.lstrip(".")'''),
]

# ======================================================================
# docs/README_EXTRACTOR_REGISTRY.md
# ======================================================================
REGISTRY_NEW_SECTIONS = '''### `register_language`

**Adds the code-fence language of a file suffix** — the name the Markdown output writes after the opening
fence of a file, so a viewer can highlight it.

**Parameters:**

| Name               | Type   | Default | Description                                                                                  |
|--------------------|--------|---------|----------------------------------------------------------------------------------------------|
| `suffix`           | `str`  |         | The suffix with its dot, lowercase (`".mjs"`).                                               |
| `language`         | `str`  |         | The language name written after the fence (`"javascript"`): not empty, no whitespace, no backtick. |
| `replace_existing` | `bool` | `False` | Allow replacing the language of a suffix that already has one. *(keyword-only)*              |

**Returns:** `None`.

**Raises:**
`ParamError` (`EXTRACTOR_CONFIG_INVALID`) — the suffix is not usable (`"py"`, `".PY"`, `"."`), the language
cannot be written after a fence (`"a b"`), or the suffix already has a language and `replace_existing` is
`False`.
`ValidationError` — a parameter is not a string.

**Example usage:**

```python
from simplibs.extractor import get_language, register_language

register_language(".lua", "lua")
get_language(".lua")                                    # -> 'lua'

register_language(".lua", "luau")                       # raises ParamError — the suffix is taken
register_language(".lua", "luau", replace_existing=True)    # fine
register_language("lua", "lua")                         # raises ParamError — a suffix starts with a dot
register_language(".LUA", "lua")                        # raises ParamError — and is lowercase
register_language(".zz", "a b")                         # raises ParamError — no whitespace in the name
```

**Where an add-on registers its languages.** In `register_all`, with `replace_existing=True` like everything else
it registers, so calling it twice changes nothing.

**Why the checks.** `"py"` and `".PY"` look right and would never match a file, because the renderer asks for the
lowercase suffix with its dot; a name with a space or a backtick would break the fence it is written into. Both
are refused when the language is registered, not discovered in every output.

<details>
<summary>🔍 Under the hood</summary>

```python
@validate_call
def register_language(suffix: str, language: str, *, replace_existing: bool = False) -> None:

    # 1. A suffix a file can have: a dot, something after it, lowercase, no whitespace
    if len(suffix) < 2 or not suffix.startswith(".") or suffix != suffix.lower() or any(char.isspace() for char in suffix):
        raise_language_suffix_error(suffix)

    # 2. The language ends up in the opening fence: not empty, no whitespace, no backticks
    if not language or any(char.isspace() or char == "`" for char in language):
        raise_language_name_error(language)

    # 3. Refuse a taken suffix unless replacing was asked for
    if suffix in LANGUAGE_REGISTRY and not replace_existing:
        raise_language_exists_error(suffix)

    # 4. Store
    LANGUAGE_REGISTRY[suffix] = language
```

The registry starts as a **copy** of the read-only table `LANGUAGE_BY_SUFFIX`:

```python
LANGUAGE_REGISTRY: Final[dict[str, str]] = dict(LANGUAGE_BY_SUFFIX)
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `get_language`

**Returns the code-fence language registered for a file suffix.**

**Parameters:**

| Name     | Type  | Description                                                    |
|----------|-------|----------------------------------------------------------------|
| `suffix` | `str` | The suffix with its dot (`".py"`); the case is ignored.        |

**Returns:** the language name (`str`), or `None` if nobody registered this suffix.

**Raises:** `ValidationError` — `suffix` is not a string.

**Example usage:**

```python
from simplibs.extractor import get_language

get_language(".py")                                     # -> 'python'
get_language(".MJS")                                    # -> 'javascript'     the case is ignored
get_language(".nothing")                                # -> None             not an error
```

**Why `None` and not an error.** A suffix without a language is normal (a `Makefile`, a `.lua` before the add-on
is installed). The Markdown renderer asks for every file and decides what to write in that case: the suffix
itself without the dot.

<details>
<summary>🔍 Under the hood</summary>

```python
@validate_call
def get_language(suffix: str) -> str | None:

    # 1. Look the suffix up, lowercased like the keys
    return LANGUAGE_REGISTRY.get(suffix.lower())
```

```python
# logic/render/render_markdown.py
language = get_language(suffix) or suffix.lstrip(".")
```

</details>

[▲ Back to top](#-table-of-contents)

---

### `list_languages`

**Lists the registered code-fence languages**, sorted by suffix.

**Parameters:** none.

**Returns:** a new `dict[str, str]` of `suffix -> language`. Changing it changes nothing in the registry.

**Example usage:**

```python
from simplibs.extractor import list_languages

list_languages()[".py"]                                 # -> 'python'
list(list_languages())[:3]                              # -> ['.cjs', '.css', '.html']
```

<details>
<summary>🔍 Under the hood</summary>

```python
@validate_call
def list_languages() -> dict[str, str]:

    # 1. A sorted copy of the registry
    return dict(sorted(LANGUAGE_REGISTRY.items()))
```

</details>

[▲ Back to top](#-table-of-contents)

---

'''

EDITS["docs/README_EXTRACTOR_REGISTRY.md"] = [
    E('''# 🧩 `registry` — Profiles and Renderers by Name''',
      '''# 🧩 `registry` — Profiles, Renderers and Languages by Name'''),
    E('''and the **output formats** (`"markdown"`).''',
      '''the **output formats** (`"markdown"`) and the **code-fence languages** of file suffixes (`".py"` → `"python"`).'''),
    E('''There are **two registries**''',
      '''There are **three registries**'''),
    E('''| **Renderers**     |''',
      '''| **Languages**     | the suffix (`".py"`)                 | the fence language (`"python"`) | `register_language` (the library, add-ons, you) | `get_language`, `list_languages`, the Markdown renderer |
| **Renderers**     |'''),
    E('''Two things exist **as soon as the package is imported**''',
      '''Three things exist **as soon as the package is imported**'''),
    E('''`markdown` and `plain`. That is why the extractor is useful without any add-on.''',
      '''`markdown` and `plain`, and the code-fence languages of the built-in table. That is why the extractor is useful without any add-on.'''),
    E('''The two dictionaries themselves (`PROFILE_REGISTRY`, `RENDERER_REGISTRY`)''',
      '''The three dictionaries themselves (`PROFILE_REGISTRY`, `RENDERER_REGISTRY`, `LANGUAGE_REGISTRY`)'''),
    E('''Both `register_*` functions refuse a name that is taken''',
      '''All three `register_*` functions refuse a name or a suffix that is taken'''),
    E('''| `list_formats`        | renderers | the registered formats, sorted                                       |''',
      '''| `list_formats`        | renderers | the registered formats, sorted                                       |
| `register_language`   | languages | adds the fence language of a file suffix                             |
| `get_language`        | languages | returns the language of a suffix, or `None`                          |
| `list_languages`      | languages | the registered languages, sorted by suffix                           |'''),
    E('''* [`list_formats`](#list_formats)
''',
      '''* [`list_formats`](#list_formats)

**Code-fence languages**

* [`register_language`](#register_language)
* [`get_language`](#get_language)
* [`list_languages`](#list_languages)
'''),
]

# ======================================================================
# docs/logic/README_EXTRACTOR_TRANSFORM.md
# ======================================================================
BY_SUFFIX_SECTION = '''### `by_suffix`

**Gives one step to every suffix of a list** and returns the mapping `suffix -> step` that `Profile.steps`
takes. A step sees only the text, so a profile that cleans six JavaScript suffixes alike has to say so with a
mapping; this builds it.

**Parameters:**

| Name       | Type            | Description                                                      |
|------------|-----------------|------------------------------------------------------------------|
| `step`     | `Action`        | The pipeline of a profile.                                       |
| `suffixes` | `Sequence[str]` | The suffixes it applies to (`".js"`, `".tsx"`).                  |

**Returns:** a new `dict[str, Action]`.

**Raises:** `ValidationError` — `step` is not an `Action`, or `suffixes` is not a sequence of strings.

**Example usage:**

```python
from simplibs.actions import to_action
from simplibs.extractor import Profile, by_suffix

@to_action
def upper(data: str) -> str:
    return data.upper()

steps = by_suffix(upper(), (".js", ".mjs", ".cjs"))
# -> {'.js': <upper>, '.mjs': <upper>, '.cjs': <upper>}      the same object for every suffix

Profile(system="javascript", name="shout", steps=steps)      # a profile that chooses by file type
```

**The keys are checked where they are used.** `by_suffix` does not judge whether a key is a usable suffix
(lowercase, a dot, something after it); the `Profile` does, once, when it is built (`EXTRACTOR_PROFILE_INVALID`),
so a mistake is reported against the profile and its name.

**One object shared.** The same step is used for every suffix; a step holds no state.

<details>
<summary>🔍 Under the hood</summary>

```python
@validate_call
def by_suffix(step: Action, suffixes: Sequence[str]) -> dict[str, Action]:

    # 1. One entry per suffix
    return {suffix: step for suffix in suffixes}
```

</details>

[▲ Back to top](#-table-of-contents)

---

'''

EDITS["docs/logic/README_EXTRACTOR_TRANSFORM.md"] = [
    E('''## What is public
''',
      '''**A step that cannot handle a file warns.** A step that does not fully understand a file — a Python 2 source for a
Python parser, say — does not have to fail it. It returns the text as it got it and warns with
`warnings.warn("not valid Python 3")`. The loop of the run collects the warnings of the steps of **one file**:
the file stays in the output, its status is `partial`, and the text of the warning is its reason. The later steps of
a chain still run.

```python
import warnings

def clean(text: str) -> str:                            # a step of an add-on
    if not parses(text):
        warnings.warn("not valid Python 3")             # a UserWarning: the file is `partial`
        return text                                     # the text, as it got it
    return strip_comments(text)
```

Only `UserWarning` (the default category of `warnings.warn`, and its subclasses) counts; a `DeprecationWarning`
from a library inside a step says something about the code, not about the file. A step that **raises** still makes
the file `error`. The collecting is not thread-safe (`warnings.catch_warnings` changes a global), which is fine here,
because the files are processed one after another.

## What is public
'''),
    E('''# the loop body of extract(), shortened — the one broad `except` of the library: the steps are somebody else's code
try:
    output = apply_steps(text, profile.steps, path.suffix)
except Exception as exc:
    failed = dataclasses.replace(report, status="error", reason=f"transform failed: {describe_failure(exc)}")
    return failed, None''',
      '''# the loop body of extract(), shortened — the one broad `except` of the library: the steps are somebody else's code
with warnings.catch_warnings(record=True) as caught:
    warnings.simplefilter("always")
    try:
        output = apply_steps(text, profile.steps, path.suffix)
    except Exception as exc:
        failed = dataclasses.replace(report, status="error", reason=f"transform failed: {describe_failure(exc)}")
        return failed, None
# the warnings of the steps (UserWarning) are the reasons the file is `partial`'''),
    E('''Both functions are declared in the `__all__` of `simplibs.extractor.logic` and are **not** exported from the package root.''',
      '''All three functions are declared in the `__all__` of `simplibs.extractor.logic`. Only `by_suffix` is also exported from the package root, because every add-on needs it.'''),
    E('''Your programs call `extract()`; these two are documented''',
      '''Your programs call `extract()`; these are documented'''),
    E('''| `steps_for`   | picks the action''',
      '''| `by_suffix`   | gives one step to a list of suffixes (a `steps` mapping)             | add-ons, when a profile is built |
| `steps_for`   | picks the action'''),
    E('''* [`steps_for`](#steps_for)''',
      '''* [`by_suffix`](#by_suffix)
* [`steps_for`](#steps_for)'''),
    E('''### `steps_for`
''',
      BY_SUFFIX_SECTION + '''### `steps_for`
'''),
]

# ======================================================================
# docs/logic/README_EXTRACTOR_REPORT.md
# ======================================================================
EDITS["docs/logic/README_EXTRACTOR_REPORT.md"] = [
    E('''how many files are `ok`, `skipped` and `error`''',
      '''how many files are `ok`, `skipped` and `error` (`partial` is added when there is such a file)'''),
    E('''one line per failed file, then one per skipped file''',
      '''one line per failed file, then one per partial file, then one per skipped file'''),
    E('''Failed files are listed before skipped ones,''',
      '''Failed files are listed before partial ones, and those before skipped ones,'''),
    E('''applies to both together''',
      '''applies to all of them together'''),
    E('''**Errors first.**''',
      '''**Partial files.** A file that a step could not process fully is in the output, so it is counted on its own
(the `partial` count appears only when there is such a file) and listed with the reason the step gave:

```text
  files  : 2 ok, 1 partial, 1 skipped, 0 errors
  partial: src/old.py (not valid Python 3)
  skipped: logo.png (not a text file)
```

**Errors first.**'''),
    E('''    # 3. The facts
    lines += [''',
      '''    # 3. The facts; `partial` has a place in the counts only when there is such a file
    counts = [f"{len(result.ok_files)} ok"]
    if result.partial_files:
        counts.append(f"{len(result.partial_files)} partial")
    counts += [f"{len(result.skipped_files)} skipped", f"{len(result.error_files)} errors"]
    lines += ['''),
    E('''        f"  files  : {len(result.ok_files)} ok, {len(result.skipped_files)} skipped, {len(result.error_files)} errors",''',
      '''        f"  files  : {', '.join(counts)}",'''),
    E('''    # 4. Files that need a look: errors before skipped ones, capped
    for report in (*result.error_files, *result.skipped_files)[:max_listed]:''',
      '''    # 4. Files that need a look: errors, then partial ones, then skipped ones, capped
    for report in (*result.error_files, *result.partial_files, *result.skipped_files)[:max_listed]:'''),
    E('''    if not result.ok_files:
        lines.append("  nothing to extract''',
      '''    if not (result.ok_files or result.partial_files):
        lines.append("  nothing to extract'''),
]

# ======================================================================
# docs/logic/README_EXTRACTOR_RUN.md
# ======================================================================
EDITS["docs/logic/README_EXTRACTOR_RUN.md"] = [
    E('''| A **write** that fails, or is refused by the `error` policy''',
      '''| **One file** that a step could not process fully (the step warned)            | a line in the result (`status="partial"`); the file stays in the output   |
| A **write** that fails, or is refused by the `error` policy'''),
    E('''for every file that did not fail      |''',
      '''for every file that is ok or skipped  |'''),
    E('''for every failed file                 |''',
      '''for every failed file, and `<path>: partial (<reason>)` for a partial one |'''),
    E('''        if report.status == "error":
            log.warning("%s: error (%s)", report.relative, report.reason)''',
      '''        if report.status in ("error", "partial"):
            log.warning("%s: %s (%s)", report.relative, report.status, report.reason)'''),
    E('''bytes_in=sum(r.bytes_in for r in reports if r.status == "ok"),''',
      '''bytes_in=sum(r.bytes_in for r in reports if r.status in ("ok", "partial")),'''),
    E('''`ok`). A failure of this one file is reported, not raised.''',
      '''`ok` or `partial`). A failure of this one file is reported, not raised.'''),
    E('''**`bytes_out`** of the report is the size''',
      '''**A warning makes a file partial.** A step that cannot handle a file fully returns the text as it got it and
warns (`warnings.warn`, a `UserWarning`). The warnings of the steps of one file are collected here: the file stays in
the output, its status is `partial` and the warning is its reason. A step that raises makes the file `error`, as
before. See [`transform`](README_EXTRACTOR_TRANSFORM.md) for the step's side of it.

**`bytes_out`** of the report is the size'''),
    E('''    # 2. Transform; the steps are code from a profile, so any error of theirs belongs to this file
    try:
        output = apply_steps(text, profile.steps, path.suffix)
    except Exception as exc:
        failed = dataclasses.replace(report, status="error", reason=f"transform failed: {describe_failure(exc)}")
        return failed, None

    # 3. Included: remember how large the text is after the steps
    done = dataclasses.replace(report, bytes_out=len(output.encode("utf-8")))
    return done, Entry(done.relative, path.suffix.lower(), output)''',
      '''    # 2. Transform; the steps are code from a profile, so any error of theirs belongs to this file.
    #    A step that cannot handle the file fully warns instead of failing; the warnings are collected here.
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        try:
            output = apply_steps(text, profile.steps, path.suffix)
        except Exception as exc:
            failed = dataclasses.replace(report, status="error", reason=f"transform failed: {describe_failure(exc)}")
            return failed, None

    # 3. A warning of a step means the file is in the output, but not fully processed
    reasons = _partial_reasons(caught)

    # 4. Included: remember how large the text is after the steps
    done = dataclasses.replace(
        report,
        status="partial" if reasons else "ok",
        reason="; ".join(reasons) or None,
        bytes_out=len(output.encode("utf-8")),
    )
    return done, Entry(done.relative, path.suffix.lower(), output)'''),
]

# ======================================================================
# docs/README_EXTRACTOR_PLUGINS.md
# ======================================================================
EDITS["docs/README_EXTRACTOR_PLUGINS.md"] = [
    E('''**A failing add-on never stops the others.**''',
      '''**Recommendations for the profiles of an add-on:**

| Recommendation                                                                                  | Why                                                                                              |
|-------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| Name the profiles by what they do, the same in every add-on: `code-clean`, `code-no-imports`, `outline`, `src-clean`, `data-all`. | A person who knows `python code-clean` guesses `javascript code-clean`.                          |
| Give the add-on a **unique** entry-point name (`python`, `javascript`), not a shared one (`code`). | The name is how `load_plugins` reports the add-on, and two add-ons with one name hide each other. |
| Use [`by_suffix(step, suffixes)`](logic/README_EXTRACTOR_TRANSFORM.md#by_suffix) for a step shared by several suffixes. | One mapping, checked once when the profile is built.                                             |
| Let a step that cannot handle a file **warn** (`warnings.warn(...)`) and return the text as it got it; raise only for a real error. | The file stays in the output as `partial` with the warning as its reason; a raised error makes it `error` and leaves it out. |
| Register the code-fence languages of your suffixes with [`register_language`](README_EXTRACTOR_REGISTRY.md#register_language)`(..., replace_existing=True)`. | The Markdown output is highlighted, and calling `register_all` twice still changes nothing.      |
| Depend on `simplibs-extractor>=0.2.0` when you use `by_suffix`, `register_language` or `partial`. | These came with 0.2.0.                                                                           |

**A failing add-on never stops the others.**'''),
]

# ======================================================================
# README.md (hlavní)
# ======================================================================
EDITS["README.md"] = [
    E('''  the run unsuccessful.
''',
      '''  the run unsuccessful.
* **`partial` is not `error` either.** A step that cannot handle a file fully (a Python 2 source for a Python
  parser) does not fail it: the step warns, the file stays in the output as the steps left it, and the report
  says why. The run is still successful.
'''),
    E('''Profiles and renderers by name: register_*, get_*, list_*, expand_profile_keys''',
      '''Profiles, renderers and languages by name: register_*, get_*, list_*, expand_profile_keys'''),
    E('''a step that fails marks **that file** `error`''',
      '''a step that fails marks **that file** `error`, one that warns marks it `partial`'''),
    E('''| `load_plugins`         |''',
      '''| `register_language`    | Adds the code-fence language of a file suffix (`suffix`, `language`, keyword-only: `replace_existing=False`). |
| `get_language`         | The language of a suffix, or `None` (`suffix`).                                                                |
| `list_languages`       | The registered languages as a new dictionary, sorted by suffix.                                                |
| `by_suffix`            | Gives one step to a list of suffixes: the mapping `suffix -> step` that a profile's `steps` takes (`step`, `suffixes`). |
| `load_plugins`         |'''),
    E('''properties `ok_files`, `skipped_files`, `error_files`, `success`.''',
      '''properties `ok_files`, `partial_files`, `skipped_files`, `error_files`, `success`.'''),
    E('''`status` (`ok`, `skipped`, `error`)''',
      '''`status` (`ok`, `partial`, `skipped`, `error`)'''),
    E('''Literal        | `"ok"`, `"skipped"` or `"error"`.''',
      '''Literal        | `"ok"`, `"partial"`, `"skipped"` or `"error"`.'''),
]

# ======================================================================
# CHANGELOG.md
# ======================================================================
EDITS["CHANGELOG.md"] = [
    E('''## [0.1.1] - 2026-10-31''',
      '''## [0.2.0] - 2026-11-01

### ✨ Added

#### Profiles — helpers for add-ons

* `by_suffix(step, suffixes)` — gives one step to every suffix of a list and returns the mapping `suffix -> step` that `Profile.steps` takes; every add-on wrote the same three lines before. Exported from `simplibs.extractor` and `simplibs.extractor.logic`

#### Code-fence languages — a registry

* `register_language(suffix, language, *, replace_existing=False)` — adds the language the Markdown output writes after the fence of a file suffix (`".lua"` → `"lua"`); a taken suffix needs `replace_existing=True`; a suffix that is not lowercase with a dot, and a name with whitespace or a backtick, are refused
* `get_language(suffix)` — the language of a suffix (the case is ignored), or `None` if nobody registered it
* `list_languages()` — the registered languages sorted by suffix, as a new dictionary
* `.mjs` and `.cjs` in the built-in table `LANGUAGE_BY_SUFFIX`; the registry starts as a copy of it and the table itself stays read-only
* The Markdown renderer asks the registry, so the languages that add-ons register are highlighted too

#### A file that was processed only partly

* New file status `"partial"` — the file is in the output, but a step could not process it fully (a Python source that does not parse, say). A step that cannot handle a file returns the text as it got it and warns (`warnings.warn(...)`, a `UserWarning`); the extractor collects the warnings of the steps of one file and reports the file as `partial`, with the text of the warning as the reason. Other warning categories (`DeprecationWarning`, ...) are not counted; a step that raises still makes the file `error`
* `ExtractionResult.partial_files`; `success` counts a partial file as a file in the output, so a run that has only partial files is successful
* `format_summary` shows `partial` in the counts only when there is such a file, and lists partial files between the failed and the skipped ones
* The run logs a partial file as a warning

### 🔄 Changed

* `FileStatus` has a fourth value; code that handles the three old ones with an exhaustive `match` needs a branch for `"partial"`
* The size of a partial file counts in `ExtractionResult.bytes_in`, like the size of an `ok` file

### 📚 Documentation

* `README_EXTRACTOR_TRANSFORM` (`by_suffix`, a step that warns), `README_EXTRACTOR_REGISTRY` (languages), `README_EXTRACTOR_CONSTANTS`, `README_EXTRACTOR_ANNOTATIONS`, `README_EXTRACTOR_DEFINITIONS`, `README_EXTRACTOR_REPORT`, `README_EXTRACTOR_RUN` and the main `README`
* `README_EXTRACTOR_PLUGINS`: recommendations for the profiles of an add-on

---

## [0.1.1] - 2026-10-31'''),
]

# ======================================================================
# pyproject.toml
# ======================================================================
EDITS["pyproject.toml"] = [
    E('''version = "0.1.1"''', '''version = "0.2.0"'''),
]


# ----------------------------------------------------------------------
# Provedení
# ----------------------------------------------------------------------
def apply_to_file(relative: str, edits: list[tuple[str, str]], global_edits: list[tuple[str, str, int]]) -> str:
    """Vrátí `done`, `skipped` (už upraveno) nebo `failed`; při selhání soubor nezmění."""

    path = ROOT / relative
    if not path.exists():
        print(f"  ! {relative}: soubor neexistuje")
        return "failed"

    text = path.read_bytes().decode("utf-8")
    crlf = "\r\n" in text
    work = text.replace("\r\n", "\n")

    problems: list[str] = []

    # 1. Už upraveno? (všechny nové texty už v souboru jsou)
    if all(replace in work for _, replace in edits):
        print(f"  = {relative}: už je upraveno")
        return "skipped"

    # 2. Každý hledaný text musí být přesně jednou
    for find, _ in edits:
        count = work.count(find)
        if count != 1:
            shown = find.strip().splitlines()[0][:80]
            problems.append(f"nalezeno {count}× místo 1×: {shown}")

    # 3. Hromadné náhrady (FileStatus = Literal[...] je v souboru víckrát)
    for find, _, expected in global_edits:
        count = work.count(find)
        if count != expected:
            problems.append(f"nalezeno {count}× místo {expected}×: {find[:80]}")

    if problems:
        print(f"  ! {relative}: NIC NEZMĚNĚNO")
        for problem in problems:
            print(f"      - {problem}")
        return "failed"

    # 4. Provést
    for find, replace in edits:
        work = work.replace(find, replace, 1)
    for find, replace, _ in global_edits:
        work = work.replace(find, replace)

    path.write_bytes((work.replace("\n", "\r\n") if crlf else work).encode("utf-8"))
    print(f"  + {relative}: upraveno ({len(edits) + len(global_edits)} úprav)")
    return "done"


def main() -> None:
    results = []
    for relative, edits in EDITS.items():
        global_edits: list[tuple[str, str, int]] = []
        if relative == "docs/README_EXTRACTOR_ANNOTATIONS.md":
            global_edits.append((FILE_STATUS_OLD, FILE_STATUS_NEW, 2))
        results.append(apply_to_file(relative, edits, global_edits))

    print(f"\nHotovo: {results.count('done')} upraveno, {results.count('skipped')} už bylo, {results.count('failed')} selhalo.")
    if "failed" in results:
        print("U souboru, který selhal, se nic nezměnilo. Pošli mi výpis nad touto větou.")


if __name__ == "__main__":
    main()
