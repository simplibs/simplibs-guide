# 🧱 Guide: Code

Status: ✅ **settled**: all chapters are written and tried on the libraries.

How the code of a simplibs library is laid out and written, and **why**. The practices are the ones
the author's libraries follow (`actions`, `validate`, `rules`, `path`, `file`, `text`, `extractor`);
the snippets are copied from them. Tests, project setup and READMEs have their own guides:
[README_GUIDE_TESTS](../tests/README_GUIDE_TESTS.md), [README_GUIDE_STRUCTURE](../structure/README_GUIDE_STRUCTURE.md) and [README_GUIDE_RELEASE](../structure/README_GUIDE_RELEASE.md).

---

## 🧭 Table of Contents

* [0. How to read this guide](#0-how-to-read-this-guide)
* [1. The ideas behind everything](#1-the-ideas-behind-everything)
* [2. The structure of a library](#2-the-structure-of-a-library)
* [3. The anatomy of a file](#3-the-anatomy-of-a-file)
* [4. Imports](#4-imports)
* [5. Functions](#5-functions)
* [6. Classes](#6-classes)
* [7. Validation and exceptions](#7-validation-and-exceptions)
* [8. Definition elements](#8-definition-elements)
* [9. `__init__.py` and the public API](#9-__init__py-and-the-public-api)
* [10. `_DESIGN_NOTES`](#10-_design_notes)
* [11. Naming](#11-naming)
* [12. Speed versus readability](#12-speed-versus-readability)
* [13. Working with an AI assistant](#13-working-with-an-ai-assistant)
* [14. Checklist](#14-checklist)
* [Open questions](#open-questions)

[⬅️ Back to the guide](../README_GUIDE.md)

---

## 0. How to read this guide

### What this guide is

A description of how simplibs code is written, with the reason behind every choice. It is a
**direction that has proven itself, not a law**: the programmer makes the final decision, and a good
reason beats a rule. Every recommendation comes with a *Why*; where exceptions are easy to see, a
*When not* follows.

### Who it is for

* **The author**, from the first line of a new library, and again when it is raised to 1.0.0, so that the code
  looks the same everywhere.
* **Other developers** who read or extend simplibs code.
* **An AI assistant** that is handed this guide. The code it prepares is then already mostly in the
  right form, and only details are left to adjust.

### Order of authority

When the guide and an example differ, the guide wins; examples are illustrations taken from real
libraries. Where a real file differs from the guide, the text says so ("Where it differs").

### Terms

| Term                | Meaning                                                                                                                 |
|:--------------------|:------------------------------------------------------------------------------------------------------------------------|
| **logic file**      | A file that holds one function, class, rule or action: real logic, with `_DESIGN_NOTES`.                                |
| **definition file** | A file that only assigns a value or composes one from ready logic (see [3.4](#34-definition-files)).                    |
| **internal**        | Lives in a file or a folder whose name starts with an underscore. Receives validated data and never leaves the library. |
| **external**        | Leaves the library: the public API that a user calls.                                                                   |
| **orchestrator**    | A function or class that mainly calls smaller pieces in order, and holds little logic of its own.                       |
| **brick**           | A small, reusable, separately tested piece of code.                                                                     |

### What this guide replaces

The short list `konvence kodu.md`. One practice there changed: `_DESIGN_NOTES` no longer records what
changed against an older version; they describe the code **as it is now** ([3.5](#35-the-notes-describe-the-present)).

---

## 1. The ideas behind everything

Almost every practice in this guide serves one of the ideas below. When a case is not covered, ask
which idea it would serve.

### 1.1 Noise is the enemy

Code is the place where a person **thinks**. Every unnecessary element takes a bit of attention away
from the problem. The aim is code in which only the essential is present, in the form that is most
useful to the reader.

*Why:* noise tires every reader, and a dyslexic reader feels it first and most. Code that is calm for
that reader is calm for everyone.

### 1.2 The structure is a map

A file is named after the one logic it holds. The tree of folders then tells what the library
contains **without opening a single file**. Tests mirror the same tree, and the documentation
follows it down to the root and the first domains, so a trace of the structure can be found there too.

### 1.3 Bricks and a drawer

A problem is cut into small bricks. A brick that is reusable is written **once**, tested **once** and
placed where others can reach for it, so it is never thought about, rewritten or tested again. A
library is such a drawer. This is the basis of the whole simplibs system, and it repeats at every
scale: inside one file, inside a library and across libraries ([2.6](#26-where-a-brick-lives)).

### 1.4 Code reads like a story

Names read like sentences, numbered steps like the headings of a story, and `_DESIGN_NOTES` like a
note under it. The ideal reader is someone who has never programmed: they do not understand the
process, but they know every word and can guess what the author meant.

### 1.5 Fast debugging is the point

A short orchestrator and small pieces mean that a failure points straight at the culprit. Only that
piece is opened, and it holds little code, so the fix is quick. Numbered steps turn "it breaks
somewhere in this function" into "it breaks in step 3", which also works in a conversation with an
AI assistant.

### 1.6 Which practice serves which idea

| Practice                                      | Chapter | Idea                              |
|:----------------------------------------------|:--------|:----------------------------------|
| One file, one main logic; file named after it | 2       | map, bricks                       |
| Underscore: does not leave the parent folder  | 2       | map, noise                        |
| Three blocks in every file                    | 3       | noise, story                      |
| Anchors instead of blank lines in imports     | 4       | noise                             |
| One parameter per line                        | 5       | noise, map                        |
| Numbered steps                                | 5       | story, debugging                  |
| Helpers instead of deep branching             | 5       | debugging                         |
| Validation at the border only                 | 7       | noise, speed                      |
| `_DESIGN_NOTES`                               | 3, 10   | story, bricks (the future reader) |
| Descriptive names                             | 11      | story                             |

### 1.7 A middle way, not a dogma

Splitting too much is noise as well: files with one line are a map nobody can read. Where speed is the
first priority, longer blocks are acceptable. Where the work of the logic is far larger than opening
a helper file, splitting is welcome. The right place is a matter of feel; the signals are described in
chapters 5 and 12.

### 1.8 Tests are a different category

Code is where a person thinks, so it keeps blank lines to a minimum. Tests are mostly written and
lightly edited, so blank lines between their blocks are fine. See
[README_GUIDE_TESTS](../tests/README_GUIDE_TESTS.md).

---

## 2. The structure of a library

### 2.1 Levels

| Level   | Role                                                                                                          | Examples                                                                    |
|:--------|:--------------------------------------------------------------------------------------------------------------|:----------------------------------------------------------------------------|
| **00**  | The ground: the guides, the templates and the tools for making libraries. No library code that others import. | `simplibs-guide`                                                            |
| **01**  | Foundations: general bricks everybody uses. Kept small on purpose.                                            | `sentinels`, `exception`, `rules`, `validate`, `types`, `actions`, `object` |
| **02**  | Extensions of level 01 for one purpose: their own actions, rules and ready annotations.                       | `path`, `file`, `text`, `cli`                                               |
| **03+** | Specialised libraries on top of levels 01 and 02: they care about their own logic and produce values.         | `extractor` and its add-ons                                                 |

*Why:* if `rules` and `types` held every rule anybody could need, they would swell and lose their
lightness. They keep the general bricks (containers, basic types); everything specific lives in the
domain library. The rules for paths are in `path.rules`, because a user who needs path rules most
likely needs other path code too, and goes to that library for all of it.

*When not:* the levels say what a library builds on; they are a help for the map
([1.2](#12-the-structure-is-a-map)), not a rule. A library that fits none of them neatly does not have to be
forced into one.

### 2.2 One file, one main logic

**A file holds one function, class, rule, action or constant, and is named exactly like it.**

*Why:* the name tells what is inside, the tree becomes a map, a test is found by the same name, and
every unit can be tested alone.

*When not:*
* a one- or two-line piece that belongs to exactly one logic stays inside it (chapter 5 covers when a
  helper pays off);
* a class keeps its constructor and its interface in one file, and longer methods go to separate
  files (chapter 6);
* in speed-critical code a longer block is fine (chapter 12).

### 2.3 Names of files by kind

The file keeps the case of the name it holds.

| Kind             | File name                  | Example                                        |
|:-----------------|:---------------------------|:-----------------------------------------------|
| function         | the function, `snake_case` | `keep_between.py`                              |
| class            | `PascalCase`               | `Profile.py`, `SafeFileWriter.py`              |
| rule             | `PascalCase`               | `GreaterThan.py`, `HasSuffix.py`               |
| action           | `PascalCase`               | `KeepBetween.py`                               |
| annotation       | `PascalCase`               | `RecursionDepth.py`, `PathLike.py`             |
| type (data shape)| `PascalCase`               | `Finding.py`, `ArchiveReport.py`               |
| preset, constant | `UPPER_SNAKE`              | `CLEANUP_WHITESPACE.py`, `GENERATED_MARKER.py` |
| error raiser     | `raise_…`, `snake_case`    | `raise_invalid_line_range_error.py`            |
| validation       | `validate_…`, `snake_case` | `validate_library_folder_exists.py`            |

### 2.4 The folders

A trimmed tree of `simplibs-text` (level 02):

```
text/
├── actions/                  ◄── thin Action wrappers; mirror logic/
│   ├── keep/KeepBetween.py
│   └── …
├── annotations/              ◄── validated types, one per file
├── presets/                  ◄── ready values (CLEANUP_WHITESPACE.py, …)
└── logic/
    ├── _commons/             ◄── internal bricks shared by the domains
    │   └── compile_pattern.py
    ├── keep/                 ◄── one folder per domain
    │   ├── keep_between.py
    │   ├── keep_lines_matching.py
    │   └── _validations/raise_invalid_line_range_error.py
    ├── clean/…
    └── remove/
        ├── _helpers/         ◄── internal helpers of this domain
        └── _validations/     ◄── internal validations of this domain
```

| Folder                   | What lives there                                                                                    |
|:-------------------------|:----------------------------------------------------------------------------------------------------|
| `logic/`                 | The functions, grouped by domain. A domain folder is named by its topic, in one short word where the context is clear, or by what the logic does where it is not (`keep/`, `clean/`, `check_library/`; 11.5). |
| `actions/`               | The `Action` wrappers of those functions, with the same domain folders.                             |
| `rules/`                 | `Rule` classes (in domain libraries).                                                               |
| `base_class/`            | The base class of a hierarchy of the library (`Rule`, `Action`, `StyleDefiner`), with its own `_helpers/` and `_validations/`. |
| `containers/`            | Classes that hold or combine other objects of the library (`AllOf` and `Not` in `rules`, `Document` and `Table` in `markdown`). |
| `definitions/`           | Records and named definitions that the library works with (`Entry`, `FileReport`, `LoggerLevel`). |
| `protocols/`             | `Protocol` classes that say what a part of the library expects (`SimpleExceptionProtocol`). |
| `annotations/`           | Validated types built with `Annotated`, one per file.                                               |
| `types/`                 | Types of the library's own that appear in its signatures: typed dictionaries and classes that only stand for a type (`SentinelType`) (below).          |
| `presets/`, `constants/` | Ready values.                                                                                       |
| `testing/`               | Assertion tools for testing code built on the library.                                              |
| `exceptions/`            | The library's own exception classes, one per file (`GuideError` in `simplibs-guide`).               |
| `_helpers/`              | Internal helpers of one domain: families and folders of kinds (below).                              |
| `_validations/`          | Internal `validate_…` and `raise_…` functions (chapter 7).                                          |
| `_commons/`              | Internal bricks shared by several domains of the library, or by several families of one `_helpers/` (`commons/` when something above also uses it, 2.6). |

**The kinds of helpers.** Whatever is not the main logic of a folder lies in a folder of its **kind**, named by
what is inside. The kind can be read from the file names too (2.3).

| Folder         | What lives there                                                  | File names     |
|:---------------|:------------------------------------------------------------------|:---------------|
| `_constants/`  | Values the logic of this folder uses.                             | `UPPER_SNAKE`  |
| `_types/`      | Shapes of data (typed dictionaries) used only here.               | `PascalCase`   |
| `_validations/`| `validate_…` and `raise_…` functions of this logic (chapter 7).   | `snake_case`   |
| `_tools/`      | The small functions the logic calls as its steps.                 | `snake_case`   |

A folder of a kind holds its files directly: `_constants/` has no sub-folders for groups of constants, the names tell them apart.

`_tools/` is the kind by exclusion: not a value, not a shape, not a check. A new kind is not invented for
one file. The same kinds without an underscore are public: `constants/` and `types/` hold what the library
lets out, and a type that appears in a public signature is public even if nobody imports it by name
(the return type of a public function). A folder of its kind is made even for one file: a single public type lies in
`types/` and a single public constant in `constants/` (`Finding` and `MANUAL_CHECKS` in `check_library/`), so every kind is
found in the same place and nothing moves when a second one comes.

The table lists the kinds that occur in several libraries, and a kind that appears in several of them gets its row here. `logic/` and `actions/` belong to libraries of functions (`text`, `file`, `path`); libraries of classes (`regex`, `markdown`, `style`, `logger`) keep their domain folders in the root of the package and name them by the same principle (11.5).

**A folder is its main logic plus its helpers.** The main logic lies loose in the folder, and everything
that serves it lies in underscore folders of the kinds above. When the main logic comes as a family (the
sixteen `check_…` functions of one library check, the commands of a command line), the family gets a folder
of its own, named after the concept, and that folder has the same shape inside: its logic loose, its helpers
in underscore folders. A trimmed example, the folder `logic/check_library/` of `simplibs-guide`:

```
check_library/
├── check_library.py                  ◄── the main logic; it leaves the folder
├── types/Finding.py                  ◄── its public type
├── constants/MANUAL_CHECKS.py        ◄── its public constant
├── _validations/
│   └── validate_library_folder_exists.py
└── _helpers/                         ◄── serves check_library.py; nothing leaves the domain
    ├── _commons/                     ◄── shared by checks/, ignore_rules/ and repository/
    │   ├── _constants/WORKING_ROOT_FILES.py
    │   ├── is_working_file.py
    │   ├── make_finding.py
    │   └── read_pyproject.py
    ├── checks/                       ◄── a family, used by check_library.py
    │   ├── check_files_exist.py
    │   ├── …
    │   ├── _constants/COMMENT_PATTERN.py
    │   └── _tools/
    │       ├── scan_texts.py
    │       └── _read_prose_lines.py  ◄── private to _tools/
    ├── ignore_rules/                 ◄── a family, used by check_library.py
    │   ├── apply_ignore_rules.py
    │   ├── …
    │   ├── _constants/DEFAULT_IGNORED_CHECKS.py
    │   ├── _tools/matches_glob.py
    │   ├── _types/IgnoreRule.py
    │   └── _validations/
    │       ├── _raise_check_ignore_invalid_error.py   ◄── private to _validations/
    │       └── validate_ignore_rules.py
    └── repository/                   ◄── a family, used by check_library.py
        ├── iter_repository_files.py
        ├── read_repository_texts.py
        └── _constants/IGNORED_FOLDERS.py
```

The tree reads from the top. What leaves the folder has no underscore and lies in its root or in the folder of its
public kind (`types/`, `constants/`). `_helpers/` has an underscore, because it serves only `check_library.py`. The
families `checks/`, `ignore_rules/` and `repository/` have none, because something above `_helpers/` uses them;
`_commons/` has one, because only its three neighbours do. How far each thing
reaches is told by its underscore (2.5).

The shared folder is `commons`, in the plural, as the kinds are named (`_constants/`, `_tools/`). Whether it has the
underscore is again a matter of reach: in `pack_and_unpack_batches/_helpers/` it is `commons/` without one, because
`create_batch.py`, which lies above `_helpers/`, calls `pack_batch` in it.

**What is not in the package, and what is not a file.** Working notes (a file such as `!!!!!`) belong outside the package, for example into `docs/`; what lies in the package is shipped. A re-export from another library is done in the `__init__.py` by an import from its public path, not by a file that only forwards a name: such a file breaks the rule "file = what it defines", has no notes and is a reason to ask whether it is needed.

### 2.5 Underscore means: does not leave the parent folder

A leading underscore is a mark of **reach**. It is used the same way on files and on folders, at every level
of the tree:

* **With an underscore:** everything that uses it lies in the parent folder, in the files next to it and in
  what is below them. Nothing outside the parent calls it. A file `_split_lines.py` is a helper private to
  its folder; a folder `_constants/` serves the logic of the folder it lies in.
* **Without an underscore:** something outside the parent folder uses it too, so it leaves its parent.

An underscore is therefore relative to the parent and can differ along one path: `_helpers/` has one (it
serves its domain), the family `checks/` inside it has none (`check_library.py`, above `_helpers/`, uses it),
and `_constants/` inside the family has one again (only the checks next to it use it).

**Code reaches up, never down.** A file imports from the private folders of its own folder and of the folders above
it; the IDE accepts that. It does not import from a private folder nested in another branch, for example
`from .metadata._validations import …` written in a file of the root: the IDE marks it, and the tree says the same,
because that folder is private to `metadata/`. When a file of the root needs what `metadata/_validations/` also
serves, the thing is **shared**, and a shared thing lives at the **highest level where it is used** (here a
`_validations/` in the root, and the nested code reaches up to it). Two sibling folders that need one helper (`set/`
and `dict/` sharing `max_attempts`) share it one level up, in their parent, with an underscore.

| Used by | Lives in | Mark |
|:--|:--|:--|
| only the files of its folder and below | that folder | underscore |
| the files of two sibling folders | their parent | underscore |
| something outside the parent folder | a folder with an ordinary name; the file that leaves it has none | none |

A folder with an underscore holds only what stays in its parent. What is used more widely lives in a folder with an
ordinary name that says what it holds (`tools/`, `property_builders/`), not in a vague `_helpers/`; inside it a file
that does not leave the folder has an underscore and a file that leaves it has none. A file exported from a folder
with an underscore is therefore a sign that the folder or the file lies in the wrong place.

This is the picture the guide aims at, not a law: a library that departs from it for a reason of its own (a case that
nobody foresaw) is the author's call, and a check only points the departure out.

**The one exception is `shared_api/`.** When other libraries of the same family need the same private elements, the
root holds a folder `shared_api/` whose `__init__.py` only re-exports them and has an `__all__` of its own. The
root `__init__.py` does not propagate it, so it is reachable only on request, for that one purpose
(`from simplibs.<IMPORT>.shared_api import …`).

A name without an underscore is not by that fact public. `checks/` still lies in `_helpers/` and never
leaves the library; what leaves the library is told by the folders of the root and by the `__init__.py`
files (chapter 9).

**The name of a file is the name of what it defines**, so a private file names its function with the underscore
too: `_read_prose_lines.py` defines `_read_prose_lines`. A file that its folder does not export is imported by
its module, as its neighbours do (`from ._read_prose_lines import _read_prose_lines`), and its test is
`test__read_prose_lines.py`. `test_architecture` checks the name of every file against what it defines.

*Why:* internal code is called only by logic that has already validated its input. It therefore does not
validate again (chapter 7), and it stays where it belongs: the helper of a folder in its folder, the rest in
the library. The underscore shows this from the tree, with no need to read anything, and each step of a
path adds a hint: a folder without an underscore says "the code above me uses me", one with an underscore
says "only my neighbours do".

*When not:* the underscore is for code that really stays inside its parent. A name that other libraries are
meant to import does not get one, however small its file is.

### 2.6 Where a brick lives

A brick lives at the lowest common node of the logic that uses it. Seen from the users, it has four homes:

1. **One logic uses it** (one file, or the files below it): it lies in a folder of its kind next to that
   logic (2.4). A brick that one file alone needs can also be an underscore file next to it (2.5).
2. **Several logics of one folder use it**, or several families: it goes to `_commons/` (in the plural, like the
   kinds), placed in the lowest folder that contains all its users. For example `make_finding` serves the checks and
   the ignore rules of `check_library`, so it lives in `check_library/_helpers/_commons/`. If the process above those
   families uses it too, the folder loses its underscore: `pack_batch` lies in `pack_and_unpack_batches/_helpers/commons/`,
   because `create_batch.py` above `_helpers/` calls it.
3. **Another domain of the same library uses it:** the function is the main logic of its owner. It lies
   loose in the root of the owner's domain, not in `_helpers/`, and the domain exports it
   (`collect_archive_files` is used by the archive and by the batches). Several domains that need the same
   internal brick use `_commons/` at the level above them. For example `compile_pattern` serves `keep_between`
   and the other functions of `text`, so it lives in `text/logic/_commons/compile_pattern.py`.
4. **More libraries need it:** the library that owns it exports it, or it gets a library of its own
   (`simplibs-sentinels`, `simplibs-exception`).

A note on the spelling: libraries written earlier have `_common/`. That is fine until the library is touched, and no
test checks it; new code writes `commons`, so that the folders of one tree are all plural.

A check of the main logic lies in `_validations/` next to it; a check that only a helper uses lies beside
that helper. A raiser or
validator shared by sibling families lies in `_validations/` at their lowest common node (the kind of the file decides
the folder); other shared bricks go to `_commons/`.

A helper that a sibling element needs (`validate_dataclass` uses helpers of `validate_call`) is re-exported through the
`__init__.py` of its owner, and the registry says for whom (*Re-exported for `validate_dataclass`*).

*Why:* a brick placed at the right level is found where it is expected, and nothing is duplicated. The place
is not a matter of feel: when a second user appears in another branch of the tree, the brick moves up to the
node where the two branches meet, and the underscore changes with it (2.5).

*When not:* a few lines used in two places, with no sign that they will grow, may stay as two copies;
a shared brick that nobody can name is noisier than the copy ([1.7](#17-a-middle-way-not-a-dogma)).

### 2.7 Functions first, actions on top

The logic lives **once**, in a function. The action is a thin wrapper that adds no logic:

```python
from simplibs.actions import create_action
# Outers
from ...logic.keep import keep_between


KeepBetween = create_action(
    keep_between,
    main_param="text",
    class_name="KeepBetween",
)
"""Action wrapping `keep_between` — keeps the parts between a start marker and an end marker."""


_DESIGN_NOTES = """
# KeepBetween — Action Over `keep_between`

## Purpose
`KeepBetween(start="# region", end="# endregion")` — one marked region of a file.

## Shape
Main input: `text`. Options: `start` (required), `end` (required), `include_markers`, `flags`, `separator`. Text in, text out.
"""
```

*Why:* the logic is tested once, as a function; the action only connects it to a pipeline. The
variants of an action and how to choose between them are in chapter 8.

### 2.8 Checklist

Look at whether:

* [ ] Every logic file holds one logic and is named after it, in the case of its kind.
* [ ] Whatever is not the main logic lies in a folder of its kind (`_constants/`, `_types/`, `_validations/`,
  `_tools/`; public: `constants/`, `types/`), even if it is one file, and the main logic lies loose in its folder.
* [ ] An underscore is there exactly when only the parent folder uses the thing; a name without an underscore
  is used from outside its parent.
* [ ] A shared brick lives in the lowest common folder of its users, and moves up when another branch starts
  to use it.
* [ ] A function that another domain uses is main logic in the root of its owner's domain.
* [ ] Actions contain no logic of their own.

---

## 3. The anatomy of a file

### 3.1 Three blocks

Every logic file has the same three parts, in the same order:

| Block              | Where  | What it holds             | How it behaves                            |
|:-------------------|:-------|:--------------------------|:------------------------------------------|
| 1. Imports         | top    | everything the file needs | one compact block, so the eye can skip it |
| 2. Code            | middle | the logic itself          | the only part that needs reading          |
| 3. `_DESIGN_NOTES` | end    | why it is built this way  | quiet until someone needs it              |

### 3.2 A real example

`text/logic/keep/keep_between.py` (the shared folder is spelled `_commons`, see 2.6):

```python
from simplibs.validate import validate_call
# Outers
from ...annotations import Pattern
from .._commons import compile_pattern


@validate_call
def keep_between(
    text: str,
    start: Pattern,
    end: Pattern,
    *,
    include_markers: bool = True,
    flags: int = 0,
    separator: str = "\n",
) -> str:
    """Keep only the parts of a text between a start marker and an end marker.

    Args:
        text: The text.
        start: Marker where a kept part begins.
        end: Marker where it ends; looked for after the start marker.
        include_markers: Keep the markers themselves too.
        flags: `re` flags for both markers; not allowed with a compiled `re.Pattern`.
        separator: What goes between the parts.

    Returns:
        The parts joined with the separator; an empty text if there is none.

    Raises:
        ParamError: If a marker cannot be compiled, or flags come with a compiled pattern.
    """

    # 1. Both markers compiled the same way as any other pattern
    start_pattern = compile_pattern(start, flags)
    end_pattern = compile_pattern(end, flags)

    # 2. Walk through the text: a start marker, then the first end marker after it
    parts: list[str] = []
    position = 0
    while position <= len(text):
        opening = start_pattern.search(text, position)
        if opening is None:
            break
        closing = end_pattern.search(text, opening.end())
        if closing is None:
            break

        # 2.1 What is kept of this part
        if include_markers:
            parts.append(text[opening.start():closing.end()])
        else:
            parts.append(text[opening.end():closing.start()])

        # 2.2 Continue after the part; always at least one step forward
        position = max(closing.end(), opening.start() + 1)

    return separator.join(parts)


_DESIGN_NOTES = """
# keep_between — From Marker to Marker

## Purpose
Cut a region out of a text: everything between `# region` and `# endregion`,
or between `<body>` and `</body>`.

## Two Searches Instead of One Combined Regex
Gluing the markers into `(start)(.*?)(end)` would use only the SOURCE of a
compiled marker and silently lose its flags. Searching for the start and then
for the end keeps each marker exactly as given, and a lookbehind in the end
marker still sees the text before it.

## Parts Do Not Overlap
The search for the next start continues after the end marker. A start marker
without an end marker after it ends the search; what follows is not a part.
The marker may span lines — nothing here works line by line.

## Empty Markers
A marker that matches nothing (`a*`) is allowed, but the loop always moves at
least one character forward, so it cannot run forever.
"""
```

What to see in it:

* The **imports** form one block. External libraries come first; the `# Outers` anchor follows with
  imports that begin with more than one dot (`...annotations`, `.._commons`). Imports that begin with
  a single dot would follow under `# Inners` (chapter 4).
* **One parameter per line**, so the number of parameters is visible at a glance, and the return type
  stands apart. Options that must be named come after `*`.
* The **docstring** states the essentials. This function is external, so it is longer and lists only
  the errors specific to its course (chapter 5).
* The body is **numbered**: `# 1.`, `# 2.`, and `# 2.1`, `# 2.2` for the steps inside step 2. Each
  comment names what the step is for.
* `_DESIGN_NOTES` explain the decisions: *why* two searches and not one regex, *what* happens with
  overlaps and with empty markers.

### 3.3 Why this order

The three blocks run from the least important to the most important and then to the "just in case":
the imports are rarely what a reader is after, so they are folded into one block and do not take the
eye; the code is the middle of the file and takes all of it; the notes wait below and bother nobody.
The same shape in **every** file means the reader never has to find where things are.

### 3.4 Definition files

A file that only assigns a value or composes one from ready logic, and has a docstring under it for
the hover, has **no** `_DESIGN_NOTES`. The `types` library is made of such files:

```python
from typing import Annotated
from simplibs.rules import not_empty


dict_not_empty = Annotated[dict, not_empty]
"""Validated type for a non-empty dictionary.

Init Params:
    (no parameters)

Validation pipeline:
    1. Value must be of type `dict`.
    2. Value must not be empty (must contain at least one item).

Example:
    @validate_call
    def process(data: dict_not_empty): ...
"""
```

*Why:* the notes would either repeat the docstring or repeat a text that is the same for all such
files, and that text belongs in the library README.

*When not:* the same question decides for every kind of file. A constant, an annotation of a domain library
(`RecursionDepth` carries a decision) and a preset get notes when they have something to explain that their
docstring does not (`CLEANUP_WHITESPACE` explains how it is meant to be used); a plain composition goes without.

A **parametrized** one is the same: a function whose only job is to compose a value from ready logic (`dict_length(exact)` returns `Annotated[dict, has_length(exact)]`) is a definition file, and its docstring is the hover.

*The architecture test knows them.* `tests/test_architecture.py` asks for the notes in every file, except in the files named in its list `DEFINITION_FILES`: paths relative to the package, written as globs (for example `collection/*/direct/*.py`). The list is empty in a new library, so the exception is a decision of the author, written in one place. A file in the list that does have notes still keeps them as the last statement.

A **type** (a typed dictionary that carries data between functions, such as `Finding` or `ArchiveReport`) is a
definition file as well. The class has a docstring with a `Keys:` list, which is its hover. It gets notes by the
same question: `Finding` explains why its id is built from the check and the path, which the docstring does not
say.

### 3.5 The notes describe the present

`_DESIGN_NOTES` describe the code **as it is now**. When the code changes, the notes are rewritten
with it. What changed over time belongs to the CHANGELOG, and a list of "what is new since the last
version" has no place in the notes.

History is welcome in one form only: as part of the explanation of a construction ("it used to be done
this way; that did not suit because ..."), which tells the next reader why the code is built as it is.

*Why:* the notes are a cover letter to the current code. A reader who finds the history there has to
work out which part is still true. What to put in them is in chapter 10.

*When not:* a short "formerly X, it did not suit because Y" stays where it spares the reader from trying
X again.

### 3.6 Checklist

Look at whether:

* [ ] The file has three blocks in this order: imports, code, `_DESIGN_NOTES`.
* [ ] Only a definition file (see 3.4) is without `_DESIGN_NOTES`.
* [ ] The notes match the current code and are no list of changes; a former way appears only as the
  reason for the current one.

---

## 4. Imports

### 4.1 Relative inside the library, absolute for everything else

**Imports of code from the same library are relative. Absolute imports are for the standard library
and for other libraries, and are written first.**

*Why:* the top of a file then answers two questions at a glance. What does this file borrow from
outside (the absolute lines)? What does it use from its own library (the relative ones)? The number of
dots adds a third answer: one dot is a neighbour, more dots is code from higher up the tree.

### 4.2 One block, with anchors

All imports form **one block with no blank lines**. The parts are told apart by anchors, in this
order:

| Part | Anchor          | What goes there                                                                                                      |
|:-----|:----------------|:---------------------------------------------------------------------------------------------------------------------|
| 1    | none            | absolute imports: the standard library first, then other libraries                                                   |
| 2    | `# Outers`      | relative imports with **more than one dot** (`..`, `...`): code from higher up                                       |
| 3    | `# Inners`      | relative imports with **exactly one dot**: neighbours in the same folder and below                                   |
| 4    | `# Annotations` | everything that exists only for type analysis: an `if TYPE_CHECKING:` block with its imports, `TypeVar`, `ParamSpec` |

An anchor appears only when something stands under it; a file with no relative imports has none.

```python
import dataclasses
import functools
import inspect
from typing import Any, Callable, TypeVar, overload
from simplibs.rules import Rule
# Outers
from ..validate_call import compile_parameter_rules, lazy_signature_state
# Inners
from ._helpers import get_dataclass_context_string
from ._validations import raise_not_a_dataclass_error
# Annotations
C = TypeVar("C")
```

A type import stays under `# Annotations` even when it has more than one dot; it is not listed under
`# Outers`:

```python
from typing import TYPE_CHECKING, TypeVar
# Inners
from ._helpers import build_context
# Annotations
if TYPE_CHECKING:
    from ..rules import Rule
T = TypeVar("T")
```

*When not:* an import that the code also uses at run time is not a type import: it stays where its dots
put it (`# Outers` or `# Inners`).

*Why:* a blank line is noise. If every group were separated by one, the eye would stop at each gap and
the top of the file would look like four small topics. With anchors in their place the block stays one
whole, and it is still easy to find your way in it. The result is a monolith the mind learns to skip
without a thought, so it moves straight on to the code unless something in the imports is the point.

Not this, although it is the usual style:

```python
import dataclasses
import functools

from simplibs.rules import Rule

from ..validate_call import compile_parameter_rules

from ._helpers import get_dataclass_context_string
```

### 4.3 Many names: one per line

When one import brings several names and the line would be long, the names go into parentheses, one per
line, with a trailing comma:

```python
# Inners
from ._helpers.resolvers import (
    resolve_class_name,
    resolve_param,
    unwrap_log_this_and_validate_call,
)
from ._helpers.creators import (
    create_init_and_slots,
    create_call,
    create_act,
)
from ._helpers.validations import (
    validate_param_kinds,
    validate_params_annotations,
    validate_return_annotations,
    raise_action_instance_error,
)
```

*Why:* the same reason as for parameters (5.1): the number of names shows at a glance.

### 4.4 Across folders, to the folder

What a folder exports in its `__init__.py` is imported through the **folder**, not through the file inside
it: `from ...logic.keep import keep_between`, `from .._commons import compile_pattern`. An internal
file that the folder does not export is imported from the file (`from ._helpers.resolvers import resolve_param`),
and so are neighbours inside one folder (`from .is_link_like import is_link_like`).

*Why:* the `__init__.py` is the face of a folder (chapter 9), so the files behind it can be moved or
renamed without touching the code that uses it. What is not in the face is not meant for the outside.

*When not:* where going through the folder would make a circle (the `__init__.py` imports the very file
that imports from it), import from the file.

The same way out helps when only the type checker sees the circle. A file is often named after the object in it
(`Action.py` holds `Action`), and inside a circle, even one closed by a local import, `mypy` may then take the name
for the **module**: it reports `Module not callable` or `Module … is not valid as a type`. The import from the file,
`from ..base_class.Action import Action`, tells it what is meant. It is worth doing where the checker complains, not
everywhere, and without reaching into a private folder from outside (2.5).

### 4.5 When two files need each other

A circle of imports (A needs B, B needs A) is most often a sign that a third thing is missing. The cures, in the
order the guide prefers them:

1. **Cut the circle by structure.** The part both need moves to a file that lies lower, and both import it. With
   files as small as these, this is usually enough.
2. **A mark on the class instead of an import.** When the import is there only to ask "is this one of ours?", the
   class carries a marker (`__core_class__`) and a property of the metaclass reads it (`inner.is_core_class`), so
   nothing is imported.
3. **`TYPE_CHECKING` for annotations.** A circle that exists only in type hints is imported under
   `if TYPE_CHECKING:` (anchor `# Annotations`) and costs nothing at run time.
4. **A local import, as the last resort.** The import stands inside the function, at its beginning, with a comment
   that names the circle (`# Local import: breaks the circle registry -> randomizers -> registry`), and the notes of
   the file have a section **Local Import** with the reason. The layer test lists it as an allowed exception, with
   the same reason (see the tests guide).

*Why:* a local import hides a circle instead of removing it, so it is allowed only where the circle is real and the
reason is written down.

*A trap:* when a file has the name of the function it defines (`tools/raise_location_offset.py`) and the
`__init__.py` imports the function, the name `raise_location_offset` in the package is the **function**, and
`import pkg.tools.raise_location_offset` no longer gives the module. A test that patches or reloads the module goes
through `sys.modules["pkg.tools.raise_location_offset"]`.

### 4.6 Checklist

Look at whether:

* [ ] One block, no blank lines; absolute imports first.
* [ ] Anchors in the order `# Outers`, `# Inners`, `# Annotations`, only where used.
* [ ] `# Outers` has more than one dot, `# Inners` exactly one; what exists only for type analysis stands
  under `# Annotations`.
* [ ] What a folder exports is imported through the folder; an internal file it does not export, from the file.
* [ ] A circle of imports is cut by structure, a mark or `TYPE_CHECKING`; a local import has a comment naming the circle and a **Local Import** section in the notes.

---

## 5. Functions

### 5.1 The signature

The ideal is that **each parameter has its own line**, which works as an optical anchor. A function with a
single parameter may stay on one line, and a method that has only `self` may be written either way, as the
situation asks.

```python
def is_blank(line: str) -> bool:
```

A function with more parameters is split, for example:

```python
def read_lines(
    path: Path,
    *,
    encoding: str = "utf-8",
) -> list[str]:
```

*Why:* one glance tells whether the function takes one, two or many parameters, and the return type
stands apart on the closing line. Adding or removing a parameter changes one line.

How it looks in the libraries: a function with no parameter, or with one, mostly keeps a single line;
with three or more it is split; with two both forms occur (the one-line ones are mostly internal
helpers). Options that must be named come after `*`, and a catch-all `**overrides` goes last (see
`keep_between` in 3.2 and `extract` in 5.4).

*When not:* two short parameters in an internal helper may stay on one line when that reads better.
This is a preference, not a rule.

One parameter per line holds for inner functions too (`wrapper(*args, **kwargs)`, an override of a method of the
standard library).

### 5.2 The docstring: two worlds

The docstring has to tell a user what they need, and it should not push the code away. These two goals
pull in different directions, so the docstring depends on who reads it.

|          | Internal (`_helpers/`, `_validations/`, dunder methods) | External (leaves the library)                                                                  |
|:---------|:--------------------------------------------------------|:-----------------------------------------------------------------------------------------------|
| Reader   | someone debugging, who wants to see the code            | a user who sees it in a hover                                                                  |
| Content  | a short description, `Args`, `Returns`                  | the first sentence says everything; then `Args`, `Returns`, `Raises`, `Example` where it helps |
| Length   | as short as the contract allows                         | as long as it is useful to the user                                                            |
| `Raises` | not listed                                              | only errors specific to the course of the code                                                 |

A class exported from the root (for example a mixin that the user puts into their own declarative class) is **external**: its hover shows what it brings, what it requires and what to take care of; its dunder methods stay internal. A dunder method of a **public** class that the user triggers by syntax (`registry[...]`, `del registry[...]`) may have `Raises`, because the user meets those errors.

The sections follow the Google style: `Args:`, `Returns:`, `Raises:` and `Yields:`, with `Example:` where it
helps. The definition files of validated types (3.4) add two sections of their own, `Init Params:` and
`Validation pipeline:`, for what a hover has to show there. An explanation that does not fit into the pipeline may go
into an optional `Detailed description:`, after `Validation pipeline:` and before `Example:`.

*When not:* a one-line docstring needs no sections, and an `Args` entry that only repeats the name of the
parameter is noise (1.1).

Further points:

* **The first sentence stands alone**, because the hover shows it first.
* **`Args` describe meaning and limits, not types.** The hover already shows the signature.
* **`Raises` does not list the check of the arguments.** Invalid input is the automatic behavior of every
  validated function, so `ParamError` from that check is written once in the README of the library,
  not in each docstring. What is listed are errors the user can see coming: `NotFoundError` for a
  missing path, `AccessError` for a locked file.
* **`Example` is added when it saves the reader from reading the code,** not by default.
* **A generator has `Yields:`** in place of `Returns:`.
* **A `raise_…` and a `validate_…` keep `Raises:`** although they are internal, because raising is what they do.
* **The "why" belongs to `_DESIGN_NOTES`**, so the docstring stays about what and how to use.

An internal docstring from `path/logic/checks/_helpers/to_path.py`:

```python
def to_path(value: Any) -> Path | None:
    """Turn a path candidate into a `Path` without touching the disk, or return None.

    Used by every rule, which must never raise on a bad input — a value
    that cannot be a path simply fails the rule.

    Args:
        value: Any value; only a `str` or a `Path` is a path candidate.

    Returns:
        The `Path` with a leading `~` expanded, or `None` if `value` is not
        a `str`/`Path`, is blank, contains a null byte, or cannot be
        expanded.
    """
```

*Why:* an internal piece is read by the one who debugs and wants the code, while an external one is
read in a hover by someone who cannot see the code at all, so it deserves to be longer.

*Where it differs:* internal docstrings range from a few lines (`is_blank`) to a dozen (`to_path`, which
also says who uses it). The length follows how much the contract needs to say, not a number.

### 5.3 The body: numbered steps

**The body is divided into steps, and each step has a short numbered comment above it.** That is the usual
form; the exception is named below.

```python
from pathlib import Path
from typing import Any


def to_path(value: Any) -> Path | None:
    """Turn a path candidate into a `Path` without touching the disk, or return None.

    Used by every rule, which must never raise on a bad input — a value
    that cannot be a path simply fails the rule.

    Args:
        value: Any value; only a `str` or a `Path` is a path candidate.

    Returns:
        The `Path` with a leading `~` expanded, or `None` if `value` is not
        a `str`/`Path`, is blank, contains a null byte, or cannot be
        expanded.
    """

    # 1. Only str and Path instances are path candidates
    if not isinstance(value, (str, Path)):
        return None

    # 2. A blank string would silently become the current directory
    if isinstance(value, str) and not value.strip():
        return None

    # 3. A null byte makes every later filesystem call raise ValueError
    if "\0" in str(value):
        return None

    # 4. Expand "~" — pure string work, no stat/resolve syscalls
    try:
        return Path(value).expanduser()

    # 5. "~unknown_user" or another unusable value — not a path
    except (RuntimeError, OSError, ValueError):
        return None
```

How it works:

* The number heads a **step**, which is one or more lines that do one thing. It is not a comment on every
  line.
* The comment is short and says what the step is for. A longer explanation goes below it.
* A branch inside a step gets a sub-number (`2.1`, `2.2`), and a branch of that branch a third level
  (`2.2.1`).
* A `try` and its `except` each get their own step (4 and 5 above).
* A blank line stands before every numbered comment, and one after the docstring.

*Why:*
* A comment above every line is noise. A **number** turns the comment into a heading with a role, so
  it carries information: the flow, and how many steps the function has, is visible at once.
* A sub-number shows that the inner steps belong to one branch of the main flow.
* In a conversation about a bug it is enough to say "it breaks in step 3", with no searching.
* The numbers make every file look the same, and after a while the code reads easily. Comments without
  numbers felt uneven: disturbing in simple places, missing in others.

A one-line function can do without numbering. In practice even `is_blank` has its `# 1.`, so this is
optional:

```python
def is_blank(line: str) -> bool:
    """Check whether a line holds nothing but whitespace.

    Args:
        line: One line, without its newline.

    Returns:
        True for an empty line and for a line of spaces, tabs and other whitespace.
    """

    # 1. Whitespace only
    return line.strip() == ""
```

A raiser that has nothing to prepare has one step, and it is still numbered (`# 1. Raise the card`).

### 5.4 When a function becomes an orchestrator

A long function with deep nesting works well as a **list of calls**. The detail moves into small
functions, and the function itself keeps only the order of the steps.

The signals, none of which is a rule:

| Signal                                | What helps                                                                       |
|:--------------------------------------|:---------------------------------------------------------------------------------|
| numbering gets deep (`2.2.1.1`)       | move the inner branch into a helper; the main function keeps `2.1`, `2.2`, `2.3` |
| the code does not fit on the screen   | a candidate for splitting                                                        |
| a block computes one separable thing  | extract it and name it by what it does                                           |
| the piece has one or two lines        | leave it where it is                                                             |

In practice most numbered functions stay on one level, a few reach two, and three is rare.

`extract` from `simplibs-extractor` is an orchestrator: five steps, and each hands the work to a function
that can be opened on its own.

```python
def extract(
    config: ExtractionConfig | None = None,
    *,
    logger: Any = None,
    **overrides: Any,
) -> ExtractionResult:
    """Run one extraction: select, read, transform, render, write, report.

    Takes a ready `ExtractionConfig`, plain keyword values
    (`extract(source=".", profile="python/code-clean")`), or both: the
    keywords then change a copy of the config.

    Args:
        config: A ready config, or `None` to build one from the keywords.
        logger: Where progress goes: a `SimpleLogger`, a standard `Logger`, or `None` for silence.
        **overrides: Fields of `ExtractionConfig` to set or to change.

    Returns:
        The result: per-file reports, sizes, the output path, and whether
        anything was written. Problems with single files are inside it.

    Raises:
        ParamError, NotFoundError: For a configuration that cannot run (unknown
            field, missing source, unknown profile or format).
        AlreadyExistsError, StateError, AccessError, ConversionError: From the
            write, when the output cannot be written.
    """
    started = time.perf_counter()
    log = RunLog(logger)

    # 1. Resolve and check everything that can fail before any file is touched
    plan = resolve_config(config, overrides)
    cfg, profile = plan.config, plan.profile
    log.info("Extracting %s with profile %s", cfg.source, profile.key)

    # 2. Select
    paths = select_sources(plan)
    log.info("Selected %d file(s)", len(paths))

    # 3. Read and transform, file by file; a bad file is reported, never fatal
    reports: list[FileReport] = []
    entries: list[Entry] = []
    for path in paths:
        report, entry = process_source(path, plan)
        if entry is not None:
            entries.append(entry)
        reports.append(report)
        if report.status in ("error", "partial"):
            log.warning("%s: %s (%s)", report.relative, report.status, report.reason)
        else:
            log.debug("%s: %s%s", report.relative, report.status, f" ({report.reason})" if report.reason else "")

    # 4. Render and write — only when there is something to write
    rendered = ""
    written = False
    target = cfg.target
    if entries:
        context = RenderContext(build_title(cfg), cfg.source, profile.key, cfg.add_tree)
        rendered = get_renderer(plan.format)(entries, context)
        target = write_output(cfg.target, rendered, cfg.overwrite, cfg.dry_run)
        written = not cfg.dry_run
    else:
        log.warning("Nothing to extract - no file was written")

    # 5. Report
    result = ExtractionResult(
        config=cfg,
        profile_key=profile.key,
        target=target,
        written=written,
        dry_run=cfg.dry_run,
        files=tuple(reports),
        bytes_in=sum(r.bytes_in for r in reports if r.status in ("ok", "partial")),
        bytes_out=len(rendered.encode("utf-8")),
        tokens_estimate=estimate_tokens(rendered),
        duration=time.perf_counter() - started,
    )
    (log.success if result.success else log.warning)("Done: %s", target)
    return result
```

*Why:* a short piece is readable without any context, it is easy to test, and when something breaks the
step that points at the culprit is the only one to open. This does not mean jumping between files all
the time: the linked pieces open side by side, and only the guilty one is read.

*When not:* `walk_tree` in `path` is one of the four files that reach three levels. Its structure:

```
    # 1. Directories still to be listed, each with its depth (iterative — no recursion limit)
    # 2. List one directory at a time
        # 2.1 A directory that cannot be opened is skipped
        # 2.2 Inspect its entries; a failure while listing ends only this directory
                    # 2.2.1 Ignored names are skipped entirely — no yield, no descent
                    # 2.2.2 Learn the entry's kind (symlinks are followed for the answer)
                    # 2.2.3 Neither a file nor a directory — broken symlink, FIFO, device, ...
                    # 2.2.4 Yield the entry, then queue real directories within the depth limit
```

It is one tight loop with nested `try` blocks. Splitting it would scatter a single traversal over
several files, and the single walk is exactly what the reader wants to see, so it stays in one piece.
All four deepest files are long ones (73 to 229 lines) where a split had no clear place.

### 5.5 One and two lines

A piece of one or two lines **stays in the function that uses it**, because a call takes as much room
as the code itself and nothing is gained. The exception is a definition file (3.4), which exists for
the sake of its hover docstring.

A one-line function that does have its own file is a brick several logics share. `is_blank` lives in
`_commons/` of `text` and is used by 6 other files, so it is written and tested once (1.3).

### 5.6 Checklist

Look at whether:

* [ ] Parameters are one per line (one parameter, or a lone `self`, may stay on the line).
* [ ] External docstring: first sentence standalone, `Args`, `Returns`, and `Raises` for specific errors.
* [ ] Internal docstring: short, without `Raises`.
* [ ] The sections are named `Args`, `Returns`, `Raises`, `Yields` (not `Params`, `Return`).
* [ ] The body has numbered steps; the numbers head steps, not lines.
* [ ] Deep branching is moved into helpers, unless it is one tight loop.
* [ ] One- and two-line pieces were not extracted without a reason.

---

## 6. Classes

### 6.1 The class is a shop window

A family of libraries may have conventions of its own for its building blocks (the mixins of `base`); they are described in the documentation of that library and take precedence. Where they are not described, ask instead of reading them from the neighbouring files.

**A class file keeps the constructor, the interface and the methods of one expression or a few lines. A longer
method becomes a plain function in a `_methods/` folder, and the method in the class only calls it, passing the
state in as arguments.**

```python
    @validate_call
    def add_param(
        self,
        param: inspect.Parameter,
        *,
        _validate_call: bool = True
    ) -> None:
        """Add one parameter, subject to the exclusion, collision and order rules.

        Args:
            param: The parameter to add.
            _validate_call: Reserved switch of `@validate_call`. False skips the
                validation of the arguments; trusted internal callers pass it.

        Raises:
            ParamError: On a refused collision (`accept_double=False`), a required
                positional parameter after an optional one, or an unsupported kind.
        """
        _add_param(
            param=param,
            excluded_names=self._excluded_names,
            include_variadic=self._include_variadic,
            flat_to_kwargs=self._flat_to_kwargs,
            accept_double=self._accept_double,
            replace_double=self._replace_double,
            seen_names=self._seen_names,
            params_map=self._params_map,
        )
```

*Why:*
* The class reads as a **shop window**. It shows the interface and what the class contains, and the logic lives
  elsewhere.
* The function receives the state as arguments, so it can be **tested without building the object**.
* A failure points to one small function, as with orchestrators (5.4).
* The MRO stays flat (6.2).

*When not:* a method of one expression or a loop of a few lines stays (`get_ordered_params`, `add_params`).

### 6.2 Why not mixins

Splitting a class over mixins was tried and given up: lookup of a method goes through the MRO, so every mixin
adds a link to it. A long class with a flat MRO and plain functions behind its methods gives both a simple
lookup and logic that is separate and testable.

### 6.3 The anatomy of a class file

| Part | Notes |
| :--- | :--- |
| imports | as in chapter 4 |
| class docstring | what the class is, short |
| attributes | `__slots__`, or annotations under `# --- Attributes Type Annotations ---` |
| `__init__` | stays in the class |
| public methods | thin ones; they call the functions of `_methods/` |
| `_DESIGN_NOTES` | with a table of the state, and the reasons for the construction |

The whole file is in [section_code_classes](sections/section_code_classes.md).

### 6.4 The `_methods/` folder

```
_methods/
├── __init__.py                  ◄── exports only the entry functions
├── add_param.py                 ◄── named after the method; the entry function
├── _find_colliding_names.py      ◄── its private parts, with an underscore
└── _validations/                ◄── the errors of the class (raisers)
```

* **One file per method**, named after it. The entry function has the same name.
* **Private parts of a method** carry a leading underscore, in the file and in the function.
* **`__init__.py` exports only the entry functions.** Its notes hold the table of components.
* **The raisers of the class** live in `_methods/_validations/`.

`_methods/` has an underscore, because only the class above it uses it. The folders inside have one too
(`_validations/`), because only the methods next to them use them (2.5). A file with an underscore is a private
part of one method, used only in this folder.

*Why:* the name of a function is the name of its method, so it is clear at a glance which logic belongs to
which method, and a function that breaks is opened on its own.

*When not:* a method whose logic is a few lines stays in the class and has no file here (5.5).

### 6.5 `__slots__`

`__slots__` is the default where it makes sense: it helps speed and memory, and it was where the system started
(`simplibs-object`). A subclass declares its own `__slots__`, and an empty tuple if it adds nothing, otherwise
its instances get a `__dict__` again. A class can also go without, and then the annotations of its attributes
say what it holds (`ParameterCollector`). Whoever builds on a class decides for themselves.

### 6.6 Section banners

A class may be divided into areas with banners (*Constructor initialization*, *Rule definition*, ...). They are
optional, and a clear class can do without. They are visual anchors for areas of logic, not steps, so they do
not use the `# 1.` numbering of a function body. If they are numbered, the numbers have a closing parenthesis
(`1)`, `2)`) as bullets in order of importance. An example is in
[section_code_classes](sections/section_code_classes.md#another-shape-a-rule-class).

### 6.7 Checklist

Look at whether:

* [ ] The class holds state, constructor and thin methods; longer logic is in `_methods/`.
* [ ] The function behind a method gets the state as arguments and carries the name of the method.
* [ ] Private parts have an underscore; `__init__.py` exports only the entry functions.
* [ ] `_DESIGN_NOTES` of the class explain the state and why it is built this way.

---

## 7. Validation and exceptions

### 7.1 The border

**External code validates its input at the entrance. Internal code trusts what it is given.**

*Why:* a wrong value shows at once, at the entrance, and not halfway through a calculation. Internal pieces
stay free of validation noise, and validating inside a helper would be both redundant and unwanted (2.5).

### 7.2 Two ways to validate

|                   | The fast path                                                                           | `@validate_call`                                        |
|:------------------|:----------------------------------------------------------------------------------------|:--------------------------------------------------------|
| For               | code where speed comes first                                                            | everything more complex                                 |
| How               | a chain of plain conditions; `validate_*` calls under it run only when the chain failed | the decorator checks the arguments by their annotations |
| Cost              | none when the input is fine                                                             | small, negligible next to a complex calculation         |
| Noise in the code | a few lines                                                                             | none                                                    |

The fast path, from `HasRemainder`:

```python
    def __init__(self, divisor: int, remainder: int) -> None:

        # 1. Parameter validation
        if not (
            is_integer(divisor)
            and divisor != 0
            and is_integer(remainder)
            and 0 <= remainder < abs(divisor)
        ):
            validate_param_is_integer("HasRemainder", "divisor", divisor)
            validate_param_is_not_zero("HasRemainder", "divisor", divisor)
            validate_param_is_integer("HasRemainder", "remainder", remainder)
            validate_param_remainder_in_range("HasRemainder", divisor, remainder)

        # 2. Parameter assignment
        self.divisor = divisor
        self.remainder = remainder
```

Because the `validate_*` calls run only after the check failed, they always end in an exception, and their
time does not matter. For `@validate_call` see 7.3.

**Two traps worth knowing** when a library takes data or functions from outside: a one-shot iterator that is read twice
gives a wrong result without an error, and a `StopIteration` cannot cross a thread. Both are described in
[section_code_validation_exceptions](sections/section_code_validation_exceptions.md#two-traps-worth-knowing).

### 7.3 `_validate_call=False`

A function under `@validate_call` has the reserved keyword `_validate_call: bool = True`. A trusted internal
caller passes `False`, so data that was already checked is not checked again:

```python
    @validate_call(materialize_iterators=True)
    def add_params(
        self,
        params: Iterable[inspect.Parameter],
        *,
        _validate_call: bool = True
    ) -> None:
        """Add several parameters, one after another.

        Args:
            params: The parameters to add, in the order they are given.
            _validate_call: Reserved switch of `@validate_call`. False skips the
                validation of the arguments; trusted internal callers pass it.

        Raises:
            ParamError: As `add_param`.
        """
        for param in params:
            self.add_param(param, _validate_call=False)
```

*Why:* validate once, at the entrance, and not twice. Such a function is internal at heart, so it does not
leave the library by itself.

### 7.4 `raise_…` and `validate_…`

|             | `raise_…`              | `validate_…`                                 |
|:------------|:-----------------------|:---------------------------------------------|
| Condition   | none, it always raises | checks, and returns quietly when all is well |
| Returns     | `NoReturn`             | `None`                                       |
| Named after | the error it raises    | the thing it checks                          |

Each lives in its own file in a `_validations/` folder next to the logic that uses it (2.6). The name reads as
a sentence, so one line in the code says what happens: `raise_duplicate_parameter_error(param, colliding_name)`.
As everywhere, a file has an underscore when only the files of its folder use it (2.5):
`_raise_check_ignore_invalid_error.py`.

**One condition, one error: the condition stays in the caller.** `if not matches:` and under it
`raise_batch_empty_error()`. The reader sees what is checked without opening a file, and the card
(a dozen lines of `ParamError(...)`) is kept out of the code.

**Several conditions: one chain, and `validate_…` under it.** The conditions are written as one condition (the
fast path, 7.2); when it fails, `validate_…` calls follow, each holding one of the conditions of the chain, and the
first that finds the fault raises. The condition lives twice on purpose: in the chain for the reader, and in each
`validate_…` for the exact message.

**A `validate_…` may also stand alone**, without a chain in the caller, as usual. This is a recommendation, not a rule:
the code that describes itself better wins.

After a call of a `raise_…` **no `return` follows**: `NoReturn` already ends the flow, and a branch behind it is dead code to be deleted.

A `raise_…` is a file of its own with no condition inside. It is shared when several callers or several branches
raise the same card, and it is used once when only the caller's condition has to stay on view.

*Why:* the message of an error is written in **one place**, the condition stays in sight, and the code that detects
the problem stays clean. Full examples are in
[section_code_validation_exceptions](sections/section_code_validation_exceptions.md#where-the-condition-stands).

*When not:* a validator that many callers share (`validate_param_is_integer`) is not split either: it is one
validation and builds its card inside.

### 7.5 The error is a friend

An error of `simplibs-exception` describes what happened, passes the data, and advises how to fix it, so that
the user knows at once roughly what to do. The fields are optional and only the filled ones are printed, but
in simplibs code the **fullest sensible form** is the norm:

| Field        | What it holds                                    |
|:-------------|:-------------------------------------------------|
| `error_name` | the name in the banner                           |
| `label`      | what was checked                                 |
| `value`      | the value that failed                            |
| `expected`   | what was expected                                |
| `problem`    | what is wrong: a string, or a tuple for several lines |
| `how_to_fix` | steps that help: a string, or a tuple            |
| `exception`  | a class, a caught error, or a tuple of them, added to the parents |
| `message`, `context` | a free-text line, and extra data when it helps |

*Why:* an error that explains and advises saves the one who reads it a search of the code. The details of the
fields and of the card are in
[section_code_validation_exceptions](sections/section_code_validation_exceptions.md#the-error-card).

### 7.6 Which exception

Every library after `exception` raises through it. General errors come from there, and a library defines its own error
class only for a failure that fits none of them. `ParamError` is by far the most common.

*Why:* the libraries do not define the same errors again with slightly different names and shapes, and there is
less code to write. `exception=ValueError` (or `TypeError`) is added to the parents so that the stdlib catch
still works. The categories are in the [section](sections/section_code_validation_exceptions.md#which-exception).

**The mark of the library.** A mark is one class of a library that lets its user catch the errors of that library apart
from the others. It is a suggestion, not a duty, and there are three good ways:

* **A mark of its own,** `Simplibs<Name>Error`: where someone may want to catch exactly this library.
* **The mark of the library it extends:** a library that only builds on the logic of another, such as an add-on of
  `simplibs-extractor`, can raise with `SimplibsExtractorError`, and one `except` then covers the whole family.
* **No mark:** where nobody needs to tell the origin of an error apart, `simplibs-exception` is enough.

Where a library has a mark, its own or an inherited one, it tends to pay off to pass it wherever an error is made in its name: in its cards, `exception=(SimplibsSignatureError, ValueError)`,
and where another library validates on its behalf, `@validate_call(exception=SimplibsSignatureError)`,
`@validate_dataclass(exception=…)` and `create_action(…, exception=…)` (8.3). This holds for a library without cards
of its own too: its users can still write one `except` and need not know what it is built on.

* A mark of its own lies in `exceptions/Simplibs<Name>Error.py`, **inherits only from `Exception`**, holds nothing but its docstring
  and is exported from the root.
* A test keeps it so ([the template](../tests/templates/test_exception_origin.py.tmpl)).
* `except SimpleError` catches the errors of all the libraries; `except SimplibsSignatureError` catches those of
  this one, its own cards and the refusals made for it by a decorator that was given the mark.
* **The mark is not a promise about everything.** A missing or extra argument is a plain `TypeError` of Python, an
  error raised in the body of a function stays what it is, and so does a wrong use of the decorator itself. The README
  says so where it matters.
* The decorators take `exception=` from `simplibs-validate` 1.2.0, `create_action` from `simplibs-actions` 1.1.0.

*Also when not:* a library with an exception hierarchy of its own solves this in its own way, and a small internal tool
whose errors nobody catches by their origin does well without a mark.

*The exception library itself* cannot raise its own cards (a circular import), so it has internal errors of its own with a plain message; the rest of the rules stays. A library of level 00 with a class of its own keeps the field types of that class (`GuideError.how_to_fix` is always a tuple of steps).

A library that stands before `exception` (level 00, such as `simplibs-guide`, which has no dependencies at all) defines its own base error with a plain-text message (in `simplibs-guide` it is `GuideError`). The rest of the rules stays: a `validate_…` or `raise_…` in `_validations/`, and a message that says what happened and what to do next. *Why:* a tool that sets the other libraries up cannot depend on them.

### 7.7 `error_name`

Usually `UPPER_SNAKE_CASE`, such as `PARAM_NOT_TYPE_ERROR`. The name is a **code**, not a sentence, and
that is the reason for the form:

* it is exported unchanged in `to_dict()` and `to_json()`, and in the `LOG` mode it goes into a
  machine-readable `key=value` line, where one token needs no quotes;
* one token is easy to find with a search, to select with a double click and to compare in a test;
* if a reader prefers spaces, the display may show `_` as a space (a banner can do it); the stored name
  stays the code, and the way back from a text with spaces to a code is not safe.

**Readability decides.** A name should say at a glance what went wrong: usually the subject and the problem, with
`_ERROR` at the end (`VALIDATE_CALL_NOT_CALLABLE_ERROR`, `INVALID_PARAMETER_SOURCE_ERROR`). The name of the library or of
the domain in front is a choice: it helps when it makes the name clearer (`GUIDE_NAMES_INVALID_NAME_ERROR`), and it goes
when it turns the name into a long chain that no longer gives a clear signal. Where the library has a mark (7.6), the
origin does not have to be read from the name. One library keeps one style, and a name is written as a **literal**,
so that a search finds it.

In the call, keyword arguments are written without spaces around `=` (`error_name="..."`), as PEP 8 has it.
A signature that has both an annotation and a default value keeps its spaces (`encoding: str = "utf-8"`).

*When not:* a name that has to match an outside code (a standard, a status) may keep the form of that
code.

### 7.8 Checklist

Look at whether:

* [ ] External entrances are validated; internal code is not.
* [ ] Fast code uses the chain of conditions; the rest uses `@validate_call`.
* [ ] A repeated check is skipped with `_validate_call=False`.
* [ ] Each error is raised by a `raise_…` or `validate_…` function in `_validations/`, one per file.
* [ ] One condition: it stands in the caller, with a `raise_…` under it; several conditions: one chain with `validate_…`
  under it (a recommendation; a `validate_…` may also stand alone).
* [ ] The error card has the fullest sensible form and an exception from `simplibs-exception`.
* [ ] A library with a mark (its own or an inherited one) passes it in its cards and to the decorators that validate for it, and
  a test checks it (7.6).
* [ ] `error_name` is a code (`UPPER_SNAKE_CASE`) and the keyword arguments of the call have no spaces around `=`.
* [ ] The class named in `Raises:` is the class the code really raises, and a one-line `problem` is a string, not a tuple.

---

## 8. Definition elements

Rules, annotations, actions, presets and constants **define something that other code uses**. Each kind has its
own place, its own file-name case (2.3) and its own shape, described below.

### 8.1 Rules

A rule is a class that inherits from `Rule`. It says whether a value passes (`is_valid`), how to describe itself
in a short phrase (`describe`) and how to build the error (`build_exception`).

```python
from typing import Any
from simplibs.exception import ValidationError
# Outers
from ...base_class import Rule


class IsInteger(Rule):
    """Value must be an integer (not bool).

    Rule:
        isinstance(value, int) and not isinstance(value, bool)

    Example:
        validate(value, IsInteger())
    """

    __slots__ = ()

    # ----------------------------------------------------------------------
    # Rule definition
    # ----------------------------------------------------------------------
    def is_valid(self, value: Any) -> bool:

        # 1. Evaluate whether the value is an int (excluding bool)
        return (
            isinstance(value, int)
            and not isinstance(value, bool)
        )

    # ----------------------------------------------------------------------
    # Description definition
    # ----------------------------------------------------------------------
    def describe(self) -> str:

        # 1. Fixed phrase
        return "int"

    # ----------------------------------------------------------------------
    # Exception definition
    # ----------------------------------------------------------------------
    def build_exception(
        self,
        value: Any,
        value_name: str | None = None,
        context: str | None = None,
    ) -> Exception:

        # 1. Prepare data
        problem = f"Value {value!r} of type '{type(value).__name__}' is not an integer."
        how_to_fix = "Provide an int value (booleans like True/False are excluded)."
        exception_type = TypeError

        # 2. Build the exception
        return ValidationError(
            error_name="IS_INTEGER_ERROR",
            label=value_name,
            expected="an integer",
            value=value,
            problem=problem,
            context=context,
            how_to_fix=how_to_fix,
            exception=exception_type,
        )


# ----------------------------------------------------------------------
# Helper functions for internal validation across the project
# ----------------------------------------------------------------------
is_integer = IsInteger().is_valid



# …
```

* **The docstring** has a one-line summary, then `Rule:` (the condition, as plain as possible) and `Example:`.
* **`__slots__`** lists the attributes (an empty tuple when there are none).
* **The areas** come in this order: *Constructor initialization* (only when the rule has parameters),
  *Rule definition*, *Description definition*, *Exception definition*. The banners are optional (6.6).
* **`describe()`** returns a short noun phrase that reads well when rules are joined: `int`,
  `suffix '.py'`, `existing file & suffix '.py' & not hidden path`.
* **`build_exception()`** returns the error card (7.5) with `exception=` set to the stdlib class that fits
  (`TypeError` here).
* **The constructor validates its own parameters** on the fast path (7.2), so a wrongly built rule fails at
  once.
* **A lowercase helper** such as `is_integer = IsInteger().is_valid` gives other code a plain function for a
  quick check, with no object to build.

*Why:* a rule is used in three roles with the same code: as a check, as an annotation for `@validate_call`, and
as a gate in a pipeline. The fixed order of the areas lets the reader find any of them without reading the
others.

### 8.2 Annotations

**A validated type is made only for what a plain type cannot express.** One per file, in `annotations/`.

```python
from typing import Annotated
from simplibs.rules import is_bool, is_int, ge

RecursionDepth = Annotated[bool | int, is_bool | (is_int & ge(0))]
"""How deep a recursive scan may go.

- `True`: infinite recursion.
- `False`: no recursion (only the starting entries).
- A non-negative `int` (`0`, `1`, `2`, ...): maximum depth of traversal.
"""


_DESIGN_NOTES = """
# RecursionDepth — controlling traversal depth

## Purpose
A single shared annotation for recursive functions (`collect_paths`, `walk_tree`)
to validate depth constraints uniformly across the library.

---

## 1. Why `bool` Combined With `int`

In Python APIs, passing `True` or `False` is a clean and readable way to enable
or disable recursion entirely without remembering numeric constants like `-1`
or `sys.maxsize`. Combining `bool` with non-negative integers (`ge(0)`) gives
the exact semantics needed: infinite, disabled, or an exact maximum depth limit.

## 2. Boundary Enforcement

Negative integers (e.g., `-1`) are strictly rejected by `ge(0)`, preventing invalid
configurations at the `@validate_call` boundary.
"""
```

When the type needs a parameter, it is a function that returns the `Annotated` type (from `simplibs-types`):

```python
from typing import Any
from typing import Annotated
from simplibs.rules import has_length


def dict_length(exact: int) -> Any:
    """Validated type for a dictionary with an exact number of items.

    Init Params:
        exact (int): The exact number of key-value pairs the dictionary
            must contain.

    Validation pipeline:
        1. Value must be of type `dict`.
        2. Value's length must equal `exact`.

    Example:
        ThreeItemDict = dict_length(3)

        @validate_call
        def process(data: ThreeItemDict): ...
    """
    return Annotated[dict, has_length(exact)]
```

The docstring is what the hover shows. An annotation of a domain library has notes as well (in `path`, `file`
and `text` every one of them does), because each carries a decision, here *why `bool` stands beside `int`*. Only
the plain compositions of `simplibs-types`, such as `dict_not_empty`, are definition files without notes (3.4).

**A factory is not wrapped again.** `Annotated[str, str_length_range(3, 20)]` looks like a help for the type checker,
but the factory already returns an `Annotated` type, and wrapped in another one its rule is **silently not checked**.
Where the checker needs a plain name, give it one only for the checker:

```python
if TYPE_CHECKING:
    Username = str
else:
    Username = str_length_range(3, 20)
```

**`bool` is a subclass of `int`.** `Annotated[int, gt(0)]` accepts `True`. A numeric type that should refuse it says so:
`is_integer & gt(0)`, and for `int | float` `is_primitive_number & gt(0)`.

### 8.3 Actions

An action is a thin wrapper over a function (2.7), made with `create_action`. `main_param` names the parameter
that flows through the pipeline, and the other parameters are set when the action is built.

```python
from simplibs.actions import create_action
# Outers
from ...logic.write import write_text


WriteTextTo = create_action(
    write_text,
    main_param="path",
    class_name="WriteTextTo",
)
"""Action wrapping `write_text` — writes the configured `text` to the path flowing in."""


_DESIGN_NOTES = """
# WriteTextTo — Action Over `write_text`

## Purpose
A template or placeholder written to every path of a list: `ForEach(WriteTextTo(text="# TODO\n"))`.

## Shape
Main input: `path`. Path in, the written `Path` out. Sibling of `WriteText` (there the text flows).

## Changes the Disk
This action writes, copies, moves or deletes.
"""
```

The docstring is one sentence beginning *Action wrapping …*. The notes say what the action is for, its **Shape**
(the main input, the options, what comes out) and, for an action that writes, copies, moves or deletes, a
section **Changes the Disk**.

**When it is not clear which parameter should flow, both variants are made and named by what flows.**
`WriteTextTo` sends the *path* through the pipeline and holds the text, and its sibling `WriteText` sends the
*text* and holds the path. Both wrap the same `write_text`:

```python
from simplibs.actions import create_action
# Outers
from ...logic.write import write_text


WriteText = create_action(
    write_text,
    main_param="text",
    class_name="WriteText",
)
"""Action wrapping `write_text` — writes the text flowing in to the configured `path`."""
```

**A library with a mark (7.6), its own or inherited, passes it to the action** as well:

```python
CreateSlug = create_action(
    create_slug,
    main_param="text",
    class_name="CreateSlug",
    exception=SimplibsTextError,
)
```

It is worth writing it at every `create_action` and `to_action`, also where it changes nothing. An action takes over a
mark from the `@validate_call` of the wrapped function, so there the parameter repeats it, and the repetition is
intended: the mark belongs to the owner of the action, not to the function it wraps, and whether it could be left out
cannot be seen where the action is made. A forgotten mark is silent, because the code runs and the coverage stays
full. A function without the decorator needs the parameter. The synchronous call of an
asynchronous action then carries the mark of `actions` and of the library. A synchronous function with
`use_validations=False` has nothing to mark, and `create_action` refuses `exception=` there.

*Why:* an action carries no logic, so a second variant costs almost nothing, and each has its own use. A variant
that would have none is not made.

### 8.4 Presets and constants

A constant is a value with a docstring under it. A preset is a built value, such as a ready pipeline. Both are
`UPPER_SNAKE_CASE` and typed with `Final`. Either has notes when there is something to explain beyond its
docstring, such as what the value is for and how it is used (3.4 asks the same question for every file).

```python
from typing import Final


GENERATED_MARKER: Final[str] = "simplibs-extractor:generated"
"""The text every output carries in its first lines to mark it as generated."""


_DESIGN_NOTES = """
# GENERATED_MARKER — "This File Is Our Own Output"

## Purpose
An extraction that lands inside its own source folder would be read again on
the next run. The path alone is not enough: the `unique` policy makes
`extraction (1).md` and `backup` makes a backup file. The marker identifies
an output whatever its name is.

## Where It Is Written
In the first lines of every output, in every format (an HTML comment in
Markdown, a comment line in plain text).
"""
```

A preset composes ready actions:

```python
from typing import Final
# Outers
from ..actions.remove import SqueezeBlankLines, StripTrailingSpaces, TrimBlankEdges


CLEANUP_WHITESPACE: Final = (
    StripTrailingSpaces()
    >> SqueezeBlankLines(max_consecutive=1)
    >> TrimBlankEdges()
)
"""Tidy whitespace as a ready pipeline step: no trailing spaces, one blank line at most, clean edges."""


_DESIGN_NOTES = """
# CLEANUP_WHITESPACE — the Tidy Pass as One Step

## Purpose
`ReadText() >> RemoveMatches(pattern="# ") >> CLEANUP_WHITESPACE` — the usual
last pass after other steps left holes.

## One Object, Many Uses
It is a built chain, so it is created once and used wherever it is needed
(it holds no state). The function form is `cleanup_whitespace`; both give the same text.
"""
```

### 8.5 Checklist

Look at whether:

* [ ] A rule keeps the order of its areas, and `describe()` is a short noun phrase.
* [ ] An annotation exists only for what a plain type cannot say; the docstring serves the hover and the notes explain the decision (a plain composition in `simplibs-types` has only the docstring).
* [ ] An action has no logic, and its notes say what flows through it and when it changes the disk.
* [ ] Where the flowing parameter is unclear, both variants exist and are named by what flows.
* [ ] A constant or a preset is `Final`, in `UPPER_SNAKE_CASE`, with its docstring under the definition.

---

## 9. `__init__.py` and the public API

An `__init__.py` is the face of a folder. It re-imports what leaves the folder and describes what is inside.

### 9.1 A sub-package: plain imports

```python
from .keep_between import keep_between
from .keep_line_range import keep_line_range
from .keep_lines_matching import keep_lines_matching
from .keep_matches import keep_matches


_DESIGN_NOTES = """
# Keep Logic Sub-Package

## Purpose
Functions that keep only a chosen part of a text and drop the rest: matches,
lines, a range of lines, the part between two markers.

## Internal Components Registry

| Component              | Type     | Description                                                      |
| :--------------------- | :------- | :--------------------------------------------------------------- |
| `keep_between`         | Function | Keeps the parts between a start marker and an end marker.        |
| `keep_line_range`      | Function | Keeps lines `start` to `end` (counted from 1, both included).    |
| `keep_lines_matching`  | Function | Keeps whole lines that contain a match.                          |
| `keep_matches`         | Function | Keeps only the matches themselves, joined with a separator.      |

## Layering & Design
- The mirror of `remove`: `keep_lines_matching` and `remove_lines_matching` split a text exactly in two.
"""
```

A sub-package has **no `__all__`**. It only re-imports what leaves it, and the package root decides what is
public.

### 9.2 `__all__` only at the root and in standalone domains

`__all__` is written in the root and in a domain folder that is imported on its own, such as `rules` or
`actions`. The names are grouped by comments:

```python
from .filesystem import (
    IsDir,
    IsEmptyDir,
    IsEmptyFile,
    IsFile,
    IsPathReadable,
    IsPathWritable,
    IsSymlink,
    PathExists,
)
from .lexical import (
    AnyParentNameIs,
    HasSuffix,
    IsAbsolutePath,
    IsHidden,
    IsRelativePath,
    IsValidFilename,
    IsWithin,
    NameIs,
    ParentNameIs,
    StemIs,
)

__all__ = [
    # lexical — judge a path by its text
    "AnyParentNameIs",
    "HasSuffix",
    "IsAbsolutePath",
    "IsHidden",
    "IsRelativePath",
    "IsValidFilename",
    "IsWithin",
    "NameIs",
    "ParentNameIs",
    "StemIs",
    # filesystem — ask the disk
    "IsDir",
    "IsEmptyDir",
    "IsEmptyFile",
    "IsFile",
    "IsPathReadable",
    "IsPathWritable",
    "IsSymlink",
    "PathExists",
]
```

*Why:* a rule and an action are different kinds of thing, and they should stay visibly different at the import
line (`from simplibs.path.rules import HasSuffix`). A root that also held twenty-nine class names would drown
its thirty-odd functions.

### 9.3 What the root exports

The root exports the **functions and types** of the library. It does not export domain folders that have their
own `__all__` (`rules`, `actions`), nor internal types that never appear in a public signature. Small, tiny
annotations meant for the caller's own signatures are the exception: they go to the root.

### 9.4 The notes of an `__init__.py`

Here the structure is fixed, because the notes serve as the table of contents of the folder:

| Part                              | Content                                                                                                   |
|:----------------------------------|:----------------------------------------------------------------------------------------------------------|
| title                             | `# <Name> Sub-Package` (the root: `# simplibs-<NAME> — Package Root`)                                     |
| `## Purpose`                      | what the folder is for                                                                                    |
| `## Internal Components Registry` | a table: **Component, Type, Description**, with **everything** inside, files and folders (also those of a kind: `_constants`, `_types`, `_tools`, `_validations`), exported or not |
| optional                          | `## Layering & Design`, or what the root exports and deliberately does not                                |

Real examples of all three kinds of notes are in
[section_code_design_notes](sections/section_code_design_notes.md#the-notes-of-an-__init__py).

### 9.5 Checklist

Look at whether:

* [ ] A sub-package has plain re-imports and no `__all__`.
* [ ] `__all__` is only in the root and in standalone domains, grouped by comments.
* [ ] The notes have a Purpose and a Registry table that lists everything inside the folder.

---

## 10. `_DESIGN_NOTES`

The notes are a cover letter to the code. They hold what a reader would otherwise have to guess: why it is
built this way, what was rejected, how it relates to its neighbours. They describe the code **as it is** (3.5). They are written for the author of the future and for whoever reads the code, not for the user of the library.

### 10.1 The shape

The notes are free in content and fixed in two places:

* **The title:** `# <name>`, usually with a short phrase after a dash, for instance
  `# keep_between — From Marker to Marker`. The name is the part to keep; the phrase is optional.
* **`## Purpose`** as the first section, in most notes.

Everything else is chosen to fit the code, and so is the length: a note is often a dozen or two lines, and a
few run long.

### 10.2 Inspirations

A list of what the notes can hold. None of it is required, and each one is used where it is worth keeping.

| Section                               | Holds                                                      | Typical for              |
|:--------------------------------------|:-----------------------------------------------------------|:-------------------------|
| Purpose                               | what it is for, and a use in one line                      | all                      |
| Shape                                 | main input, options, what comes out                        | actions                  |
| Changes the Disk                      | a warning that the action writes, copies, moves or deletes | actions                  |
| Execution Rationale                   | why the code takes this route; the safeguards              | rules, logic             |
| Exception Card Design                 | which error, which `exception=`, what the fix says         | rules, raisers           |
| Description                           | why `describe()` reads as it does                          | rules                    |
| Why … / Why Not …                     | a decision and the alternative that was rejected           | anywhere                 |
| State                                 | a table of the attributes and their roles                  | classes                  |
| Behaviour Lives in Plain Functions    | why the class holds so little                              | classes with `_methods/` |
| Relationship to Siblings, Integration | how it fits its neighbours                                 | anywhere                 |
| Order, Scope Boundary, Logging        | the details that decide behaviour                          | as needed                |
| What It Refuses                       | the cases the code does not handle, on purpose             | validators               |
| Local Import                          | the circle a local import breaks, and why no other cure fits | files with a local import |
| Findings from tests                   | what the tests showed, and why the code is the way it is   | any, added later         |

The tables of the registry need not be aligned by spaces: a long name does not ask for the other rows to be reformatted.

A step-by-step explanation of an orchestrator or a class also belongs here. It is what would otherwise be
comments inside the code, and the code stays quiet.

### 10.3 Long or short

A short note is fine: a validator may say only what it relates to, what problem it solves and what it returns.
A long one costs the reader nothing, because it sits below the code and nobody has to read it until needed.

### 10.4 They are kept up

Notes grow with the code, also after the first test run. When the code changes, the notes are rewritten with it
(3.5). A former way appears in them only as the reason for the present one, not as a list of changes.

### 10.5 Checklist

Look at whether:

* [ ] A title with the name (the phrase is optional), usually followed by `## Purpose`.
* [ ] Only what is worth keeping, and what is not obvious from the code or its docstring.
* [ ] The current state; a former way only as the reason for the present one.

---

## 11. Naming

### 11.1 The test of use

**Imagine the name at the place where it is called, and ask: does the call read like a sentence a beginner
would understand?** A name that describes the process beats a name that is technically correct. The ideal is code
that someone who has never programmed can read: they do not understand the process, but they know every word.

*Why:* the name is the first documentation and the one that is read most often. It carries the story of the code
(1.4).

### 11.2 Case by kind

The case of a name follows its kind (2.3): `snake_case` for functions, methods and variables, `PascalCase` for
classes, rules, actions and annotations, `UPPER_SNAKE_CASE` for constants and presets. A leading underscore marks
an internal name (2.5).

### 11.3 Prefixes that say what a function does

| Prefix                                                              | Means                                  | Example                                |
|:--------------------------------------------------------------------|:---------------------------------------|:---------------------------------------|
| `is_`, `has_`                                                       | returns a `bool`                       | `is_blank`, `is_path_readable`         |
| `raise_`                                                            | always raises (`NoReturn`)             | `raise_duplicate_parameter_error`      |
| `validate_`                                                         | checks, and raises when it is not fine | `validate_param_is_integer`            |
| `to_`, `build_`, `resolve_`, `normalize_`                           | makes a value                          | `to_path`, `build_path_rule_exception` |
| an action verb: `keep_`, `remove_`, `write_`, `collect_`, `ensure_` | does something                         | `keep_between`, `ensure_dir`           |

An action takes the name of its function in `PascalCase` (`keep_between` becomes `KeepBetween`), and the variants of
one function are named by what flows (`WriteText`, `WriteTextTo`). A rule is named as the question it asks: most
begin with `Is` (58 of them) or `Has` (7), such as `IsFile` and `HasSuffix`.

### 11.4 Length

A normal function has two or three words. A `raise_…` or `validate_…` may be longer, because its name says a whole
sentence (7.4). None of this is a rule: the sense of the name, its self-description and the pleasure of reading
it matter more than the count of words.

### 11.5 Names of folders

**A name of a folder should let the reader guess what is inside without opening it.** Folders ask for it in two ways,
and most of the time the library already does half of the work. At the top of a library the answer to *what is this
part?* is a short noun: `cli/`, `exceptions/`, `logic/`, `templates/`.

A folder is not named like a module of the standard library (`collections`, `logging`, `typing`): inside the package and in the
mirrored tests such a name can hide the module. `collection/` says the same and hides nothing.

*A folder of a domain* (a topic of the library: `colors/`, `prompts/`, `keep/`, `inspection/`) is named by that topic.
Where the subject of the library is clear, one short word is enough: in `text` the folders `keep/`, `clean/` and
`remove/` need no object, and neither do `read/`, `write/` and `render/` in `extractor`. Where the context does not
say what the logic does, two or three words do: a verb with its object (`check_library/`, `archive_library/`,
`derive_library_names/`). Below that, the path already carries the description, so the names of inner folders and files
may be shorter.

*A vague folder.* A **public** folder `tools/`, `utils/`, `common/` or `base/` in the root says nothing about its content and invites everything; it is named by what it holds (`property_builders/`, `automate_creators/`). Only a private `_tools/` (small steps of logic shared by siblings) is a kind of folder. A domain folder of a library of classes lies in the root; a folder that serves one domain only lies inside it. `shared_api/` (2.5) is the fixed exception.

*A folder of a kind* (a sort of thing that the library holds, not a topic) is named by the kind, in as many words as it
takes to say which one: `base_class/`, not `base/`; `file_rules/`, not `rules/`, where `rules/` is already taken for the
`Rule` classes. The kinds that this guide defines (`actions/`, `rules/`, `annotations/`, `exceptions/`, `presets/`) are
clear from their definition, and the same kind keeps the same name in every library (the table in 2.4).

*Number.* A folder that holds many things of one kind is in the plural (`validators/`, `presets/`); a folder that holds one
concept with its parts is in the singular (`base_class/`, `compiler/`, `plugin/`).

*Why:* a name that has to be opened to be understood costs a click every time, and a long name where the context is clear
costs a little on every line. So the context decides: the more the library already says, the shorter the name; where the
name has to carry the meaning alone, it says it in words. A name that is a noun and a verb at once (`check`, `archive`)
makes the reader decide how to read it. `base` is a name that nobody can guess, `base_class` says what is inside.

*When not:* a word that is well known in the field of the library is clearer than a long description (`registry/`,
`handlers/`).

### 11.6 Checklist

Look at whether:

* [ ] The call reads like a sentence; a beginner would not be lost.
* [ ] The case follows the kind; a leading underscore means the thing stays inside its parent folder (2.5).
* [ ] The prefix says what the function does.
* [ ] The name of a folder lets the reader guess what is inside: one short word where the context says the rest, two or three words for a kind of thing or where the context does not.

---

## 12. Speed versus readability

### 12.1 Two costs

Opening a helper file costs a small and roughly equal amount every time. So the question is how that cost
compares with the work the logic does itself.

* Where the **logic is far more expensive** than a call (it opens a file, scans a directory, runs a process,
  builds a structure), splitting is welcome. The extra call is lost in the noise, and the code gets clearer.
* Where the **call is the cost** (a loop that runs for every entry, the constructor of a rule, a check that
  runs thousands of times), a longer block is acceptable, and the code is written so that it runs without
  hopping between files.

*Why:* readability is the first goal, but it is not bought by slowing the code where speed is the whole point.

### 12.2 The levers

| Lever                                              | What it does for speed                                | Where it is described     |
|:---------------------------------------------------|:------------------------------------------------------|:--------------------------|
| a chain of plain conditions, `validate_*` under it | the check costs nothing when the input is fine        | 7.2                       |
| `@validate_call`                                   | costs a little, so it is used where the work is large | 7.2                       |
| `__slots__`                                        | lighter objects and faster attribute access           | 6.5                       |
| a flat MRO, no mixins                              | a simple method lookup                                | 6.2                       |
| a lexical check before a check that asks the disk  | the cheap test runs first, per entry                  | the notes of `path.rules` |
| one block for a tight loop                         | one traversal is not scattered over files             | 5.4 (`walk_tree`)         |

### 12.3 Fast code stays readable

A longer block is still written as everything else: imports in one block with anchors, numbered steps, a docstring
and `_DESIGN_NOTES`. Speed is a reason for the form of the code. It is not a reason for noise.

### 12.4 A matter of feel

There is no number that says where the border runs. It is looked for each time, for each piece: whether this
part can be separated and still be worth it. The signals are in 5.4 and in the table above.

### 12.5 Checklist

Look at whether:

* [ ] A piece that runs per element or per call is kept as a block, or checked on the fast path.
* [ ] A piece whose work dwarfs a call is split without worry.
* [ ] A fast piece keeps the form of the guide: anchors, numbers, notes.

---

## 13. Working with an AI assistant

This guide is written for people and also for an assistant that prepares code. This chapter says what helps both
sides. It is a working agreement and, like the rest, a direction and not a law.

### 13.1 What to hand over

* **This guide**, and the sections it points to when a topic comes up.
* **The README of the library** and **the `_DESIGN_NOTES` of the neighbouring code.** An assistant that reads the
  notes relies on them, so the same reasoning does not have to be explained again and again.
* **Two or three real files of the same kind** (a neighbouring logic file, a rule of the library), so the shape is
  copied from living code.

### 13.2 How to point at code

* **By the name of the logic**, because the file carries it.
* **By the number of the step:** "it breaks in step 3" is an exact address.
* **By the error card**, which names the field, the value and the rule.

*Why:* the numbered steps and the names are the whole reason the code can be discussed without pasting it.

### 13.3 What the assistant returns

* **New files as a numbered batch**, each starting with a `# >>> relative/path` line, so that a splitter script can create them.
  A change to an existing file is usually a small `apply_*.py` script; a zip of the changed files or a complete zip serves as well
  ([the mechanics](../collaboration/README_GUIDE_WORKFLOW.md)).
* **The notes**, written or rewritten together with the code (3.5).
* **No `TODO` comments** in code. Remarks about tests or documentation go into the chat, as text.
* **A full list of changes** in every form of delivery (a script, a batch, a zip of the changed files or a complete zip); the form is the author's choice.
* **Small edits and documentation** usually as one `apply_*.py` script: each searched text matches exactly once,
  nothing is written unless everything matches, files already changed are skipped, and `--dry-run` shows what
  would happen. The template is [`apply.py.tmpl`](../structure/templates/scripts/apply.py.tmpl).
* **One batch at a time**, agreed first, and with a statement whether anything is still needed from the author.
  Code, tests and documentation are done in separate threads, and the code thread includes everything of that
  version instead of postponing it ([the agreement](../collaboration/README_GUIDE_COLLABORATION.md)).

*Why:* the author applies files by hand and keeps control, and the structure of his project and his own exception
classes can differ from what an assistant would assume.

### 13.4 Where to ask

Where the guide leaves freedom (how far to split, whether a one-liner is numbered, how long a docstring is), the
assistant chooses by the ideas of chapter 1 and says so in one line. Where an Open question applies, or the
project has its own exception classes, it is better to ask than to guess.

### 13.5 Checklist

Look at whether:

* [ ] The guide, the library README and the neighbouring notes were handed over.
* [ ] The work came in the form the author chose (a batch, an apply script or a zip), with the notes and a list of changes.
* [ ] One batch, agreed in advance.

---

## 14. Checklist

### 14.1 Before code is handed in

Look at whether:

**Structure**
* [ ] One logic per file, named after it, in the case of its kind; the main logic lies loose, its helpers in folders of their kind.
* [ ] An underscore is there exactly when only the parent folder uses the thing.
* [ ] A shared brick lives at the lowest level that fits all its users; a function that another domain uses is main logic in the root of its domain.

**The file**
* [ ] Three blocks: imports, code, `_DESIGN_NOTES` (only a plain definition file goes without notes).
* [ ] Imports are one block; `# Outers` has more than one dot, `# Inners` exactly one; what exists only for type analysis stands under `# Annotations`.

**Functions and classes**
* [ ] One parameter per line (a single parameter may stay on the line).
* [ ] External docstring: first sentence alone, `Args`, `Returns`, specific `Raises`; internal docstring is short.
* [ ] Numbered steps; deep branching moved into helpers, unless it is one tight loop.
* [ ] A class holds state, constructor and thin methods; longer logic is in `_methods/`.

**Validation and errors**
* [ ] Entrances are validated, internal code is not; a repeated check is skipped with `_validate_call=False`.
* [ ] Each error has its `raise_…` or `validate_…` in `_validations/`, with the fullest sensible card; the condition stands in the caller when it is a single one (7.4).

**Definitions and the public face**
* [ ] Rules keep the order of their areas; an annotation exists only for what a plain type cannot say.
* [ ] An action has no logic; a constant or a preset is `Final`, in `UPPER_SNAKE_CASE`.
* [ ] A sub-package has plain re-imports; `__all__` is only in the root and standalone domains.

**Notes and names**
* [ ] The notes describe the current state and were rewritten together with the code.
* [ ] The call reads like a sentence.
* [ ] The name of a folder lets the reader guess what is inside (11.5).

### 14.2 Templates

Templates of the files this guide describes. Each has a comment on top that says where to save the file and "delete what is not needed", and marks
the places to fill in with `<PLACEHOLDER>`. The assistant fills them in while writing the code, so nothing of
them stays in a finished file. (The README templates mark places the same way; the templates of the tests and
of the project files use the tokens `@@NAME@@` and `TODO(simplibs)` instead, see the
[structure guide](../structure/README_GUIDE_STRUCTURE.md).)

| Template                     | For                                                      |
|:-----------------------------|:---------------------------------------------------------|
| `logic_function.py.tmpl`     | a logic file with an external function                   |
| `class.py.tmpl`              | a class with `_methods/`                                 |
| `rule.py.tmpl`               | a `Rule` class                                           |
| `raiser.py.tmpl`             | a `raise_…`, a `validate_…`, or both together            |
| `definition.py.tmpl`         | an annotation, an action, a constant, a preset or a type |
| `init.py.tmpl`               | the `__init__.py` of a sub-package, a domain or the root |

### 14.3 Where to see it in real code

Paths are written from the root of the library (`library/path`).

| Practice                                     | Real file                                                                          |
|:---------------------------------------------|:-----------------------------------------------------------------------------------|
| the anatomy of a file, an external function  | `text/logic/keep/keep_between.py`                                                  |
| an orchestrator                              | `extractor/logic/extract.py`                                                       |
| an internal helper with numbered steps       | `path/logic/checks/_helpers/to_path.py`                                            |
| one tight loop, deep numbering               | `path/logic/scanners/_helpers/walk_tree.py`                                        |
| a class with `_methods/`                     | `signature/collector/ParameterCollector.py`                                        |
| a rule                                       | `rules/predicates/numeric/IsInteger.py`, `path/rules/lexical/HasSuffix.py`         |
| the fast path of validation                  | `rules/predicates/arithmetic/HasRemainder.py`                                      |
| `raise_…`                                    | `signature/collector/_methods/_validations/raise_duplicate_parameter_error.py`     |
| a validation with its error inside           | `guide/logic/check_library/_validations/validate_library_folder_exists.py`         |
| helpers by kind, families, `_commons/`       | `guide/logic/check_library/` (the whole folder)                                    |
| `validate_…`                                 | `rules/predicates/_init_validators/shared_validators/validate_param_is_integer.py` |
| an action, and its sibling                   | `text/actions/keep/KeepBetween.py`, `file/actions/destinations/WriteTextTo.py`     |
| an annotation                                | `path/annotations/RecursionDepth.py`                                               |
| a constant, a preset                         | `extractor/constants/GENERATED_MARKER.py`, `text/presets/CLEANUP_WHITESPACE.py`    |
| an `__init__.py`: sub-package, domain, root  | `text/logic/keep/__init__.py`, `path/rules/__init__.py`, `path/__init__.py`        |

---

## Open questions

Things seen but not decided.

* **Library numbers** (01-…, 02-…) differ between some sources for a few libraries, so this guide
  names only the level and its role.

[🔼 Back to Top](#-guide-code)

[⬅️ Back to the guide](../README_GUIDE.md)

