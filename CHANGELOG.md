# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/),
and this project adheres to [Semantic Versioning](https://semver.org/).

---

## [1.0.0] - 2027-01-01

### ✨ Added

#### Documentation
* The flow before a larger change: analysis, write-up with the open decisions, agreement, the work in one go
* The step from `0.x` to `1.0.0` in the release guide
* A note that tests comparing `exception` exactly fail after a mark is added

#### templates
* `definition.py.tmpl` passes the mark to `create_action`
* `test_exception_origin.py.tmpl` works with a mark inherited from the extended library

### 🔄 Changed

#### Documentation
* The mark of a library is a suggestion: its own, the one of the library it extends, or none
* The mark is worth writing at every action, with the reason
* The form of delivery is free everywhere, also in the code guide and the index
* New libraries are named as the main use of the guide; the statuses of the guides have two clear meanings
* Softer wording where a sentence was about style
* Lower bounds in the examples: `simplibs-exception>=1.5.1`, `simplibs-validate>=1.3.1`

### 🐛 Fixed

#### Documentation
* The promise of a new default of `verbose` is gone; the default of the testing tools is `True`
* The description of the four sets of the guide
* Outdated lists of libraries to bring in line are gone

---

## [0.5.0] - 2026-12-27

### ✨ Added

#### Documentation
* The mark of a library is passed also to what validates on its behalf: `@validate_call`, `@validate_dataclass` and `create_action`, with a table of what carries it and what does not
* Two traps worth knowing: a one-shot iterator that is read twice, and `StopIteration` out of a thread
* An import from the file where `mypy` takes the name of an object for its module
* Line breaks in a README
* The test of behaviour of the mark

#### templates
* `test_exception_origin.py.tmpl` also checks that the decorators and `create_action` are given the mark; `UNMARKED` lists what is left without it on purpose

### 🔄 Changed

#### Documentation
* The mark is recommended also for a library without cards of its own
* Examples of lower bounds: `simplibs-exception>=1.5.0`, `simplibs-validate>=1.3.0`

#### templates
* `logic_function.py.tmpl` and `class.py.tmpl` pass the mark to `@validate_call`
* `README_MAIN.md.tmpl` says what `except` of the mark catches

---

## [0.4.0] - 2026-12-25

### ✨ Added

#### check
* Five checks of facts: `typing-differs`, `coverage-differs`, `keyword-missing`, `legend-missing` and `dependency-differs`; a rule in `pyproject.toml` can switch each of them off, with a reason

#### templates
* `test_exception_origin.py.tmpl` (in `docs/tests/templates/`): the test of the mark of a library (such as `SimplibsSignatureError`)
* Two tests in `test_architecture.py.tmpl`: a sub-package with notes has its registry table, and a relative import stands under its anchor
* A factory variant in `definition.py.tmpl`, a variant for a grouping folder in `init.py.tmpl`, commented lines for async tests and testing tools in `pyproject.toml.tmpl`

### 🔄 Changed

#### Documentation
* `error_name`: readability decides; the name of the library or of the domain in front is a choice
* A library with cards of its own usually defines a mark of its own (such as `SimplibsSignatureError`) and passes it in every card
* Parameters in a helper README: bullets or a table by readability, not by their number
* Lower bounds of `simplibs-*` dependencies: preferably the newest release; a lower one only when it was tried
* Helper README names: both forms are right, with or without the name of the library
* Collaboration: what the assistant does on its own and what it asks first; a zip and a short state after each phase

#### check
* `license-year-differs` compares the year of `LICENSE` with the first release of the CHANGELOG, not the newest
* A library that passed 0.3.0 may see new findings, from the new checks and from the anchors below

### 🐛 Fixed

#### check
* An anchor of a heading keeps the variation selector of an emoji (`⚠️`, `🛠️`, `⚙️`), as GitHub does; links without it are now reported
* The name of a regex group, `(?P<name>`, is no longer reported as a placeholder

#### templates
* The README skeleton links helper READMEs without the name of the library
* The example of `DEFINITION_FILES` no longer names a folder like the standard module `collections`

### 📋 Improved

#### Documentation
* Code guide: shared raisers, re-export for a sibling, `Detailed description:`, factories wrapped again in `Annotated`, `bool` in numeric types; the quotations of `simplibs-signature` follow its 1.0.0
* Tests guide: a branch of one Python version, exceptions of C3 and C4, shared and chaining raisers, mass changes, type checking as a local step
* README guides: elements in the root, catalogues of definitions, the second table of *Exceptions*

---

## [0.3.0] - 2026-12-19

### ✨ Added

#### templates
* `apply_with_moves.py.tmpl` (in `docs/structure/templates/scripts/`): an apply script that also moves files, creates new ones, deletes files and removes empty folders (`RENAMES`, `NEW_FILES`, `DELETES`, `CLEAN_DIRS`), with `SECTIONS`; everything is checked first, nothing is written when anything does not fit, a second run writes nothing
* `ALLOWED_UPWARD_IMPORTS` in `test_architecture.py.tmpl`: a circle of imports that cannot be cut may let one file import from a higher layer, with a reason; a line that no import uses any more fails the test
* `SETTINGS_MODULES` in `test_architecture.py.tmpl`: a settings module that defines several names on purpose is excused from "named after what it defines"
* Six tests of rules that a script can measure in `test_architecture.py.tmpl`: an `__init__.py` in every folder with sources, a complete registry in every `__init__.py`, `-> NoReturn` on every `raise_…`, no one-element tuple in `problem`, `context` and `how_to_fix`, step numbers in comments that never go down, and the use of an underscore name only from the folder that holds it and from below
* A commented extra `testing` in `pyproject.toml.tmpl`, for libraries with a `testing` sub-package

#### zips
* The set `guide-set-all.zip` replaces `guide-set-review.zip`: the whole guide, all templates and the documentation of the tool (`docs/src/`, `README_ZIPS.md`), without the code of `src/`; it is no longer tied to a review

### 🔄 Changed

#### Documentation
* Code guide 7.4 and the section on validations: the condition stands in the caller (one condition with a `raise_…`, several conditions as one chain with a `validate_…` for each), and a `validate_…` may also stand alone; a recommendation, and the example is a real pair of this library
* Code guide 2.5: code reaches up and never down into private folders; a folder with an underscore holds only what stays in its parent; a table of who uses what; the folder `shared_api/` as the one exception
* Code guide 7.5 to 7.8: the types of the card fields, `message` and `context`, a string is one line and a tuple is several, the forms of `exception=`, `error_name` as a code of a category for a shared validation, and a new item in the checklist
* New chapter 4.5 on circles of imports (structure, a mark on the class, `TYPE_CHECKING`, a local import with a comment and a **Local Import** note) and the trap of a file named like its function
* The form of delivery is the author's choice (a script, a batch, a zip of the changed files, a complete zip); only the list of every change in the reply is required (collaboration, workflow, code 13.3 and the templates `FIRST_MESSAGE` and `HANDOFF`)
* The names of helper READMEs no longer repeat the name of the library (`README_REMOVE.md`); older libraries keep theirs, one link per helper README in the main README, and an example in the guide is a real README
* Rules for the examples in a README: *Under the hood* is compared and never run, a block with `def test_` runs under pytest, results are generated and not copied by hand
* Tests guide: new rules C9 to C12 (a test does not record a broken contract, the worst order for threads, a renamed validator keeps its test, tests of protocol files), the first tests to fill in after `new`, the extra `testing`
* Workflow: the rule "one place, one edit" for apply scripts, moving and deleting files, and the steps of trying a script before it is handed over
* Classes and docstrings: a mixin exported from the root is an external element, a family of libraries may have its own conventions, dunder methods of a public class may have `Raises`
* Folders: a public `tools/` in the root is as vague as `utils/`; working notes belong outside the package; a re-export is not a file; no `return` after a `raise_…`; fail fast; the tables of a registry need not be aligned
* The README of the guide says it plainly: a departure from the guide is the author's call, and the check only points it out

#### check
* The pattern of `placeholder-left` knows the names that Python prints in angle brackets (`<string>`, `<module>`, `<frozen runpy>` and others), so a CHANGELOG may quote a traceback

#### templates
* `raiser.py.tmpl` follows the new recommendation about where the condition stands
* `test_architecture.py.tmpl` tells the layer test that every import counts, also one inside a function and one under `TYPE_CHECKING`

---

## [0.2.0] - 2026-12-04

### ✨ Added

#### templates

* `DEFINITION_FILES: list[str]` in `test_architecture.py` — paths relative to the package, as globs, of the files that only define a value or compose one from ready logic and may have no `_DESIGN_NOTES`; a file in the list that has notes still keeps them last

#### zips

* A fourth set, `guide-set-review.zip`, holds the whole guide (without `docs/src/` and `docs/zips/`) for the review of a library that already exists; the guides and `README_ZIPS.md` speak of "the sets", not of three

### 🔄 Changed

#### cli

* `new --dry-run` says `would be created / overwritten / skipped` in the counts too, so a preview cannot be taken for the real run
* `new --force` without `--yes` first lists the files it would overwrite and asks `Overwrite N existing files?`; the help of `--force` says that it overwrites every existing file
* `new` points to `simplibs-guide check` after the writing, instead of telling the author to search the files for the marker of the templates

#### check

* The manual point about the CHANGELOG tells a first release (with the five fixed sections) from a later one

#### Documentation

* The guides are worded as recommendations with their reasons, not as commands: the tests guide and the main README guide say that they are a direction and not a law; "forbidden by default" for `# pragma: no cover` became "not used by default"; a few "never" and "do not" in the workflow, README, tests and zips guides were softened or got their reason; the helper README templates give the reason for "not pseudocode"
* An assistant may return a corrected zip of an existing library, always together with the list of changes and a diff against the original; the workflow guide is described as "how files are handed over and changed"
* The three threads of a library are a recommendation with their reason (a long thread is read again at every message); one thread is fine where the reading stays small, and the smoke tests of the code go into the hand-over for the tests
* A library that already has releases writes its first release in the form of the guide like any later one: only what changed; the checklist asks for the five fixed sections in a first release only
* The tests guides, the code guide (3.4) and the architecture test say how definition files are exempt from the design notes; the tests guide tells that imports under `TYPE_CHECKING` count in the layer check
* The README of `new` describes the question with `--force`, the counts of a dry run and how to restore one file
* The names of folders in the code guide (11.5) follow a principle instead of a rule: a name lets the reader guess what is inside, in one short word where the context says the rest and in two or three words for a kind of thing or where the context does not (`keep/`, `base_class/`, `check_library/`), in the plural for many things of one kind and in the singular for one concept; the table of folders (2.4) gains `base_class/`, `containers/`, `definitions/` and `protocols/`, the row of `types/` says that it holds classes that only stand for a type as well, and the text under the table says that `logic/` and `actions/` belong to libraries of functions

### 🐛 Fixed

#### templates

* `.gitignore` of the guide agrees with its template: the tools copied into the root of the library are ignored as `/_create_files.py` and `/_create_code_zip.py`, not as paths in `/__DOC__/` where no such files lie; `simplibs-guide check` no longer reports the file as different from the template

#### Documentation

* The index says that `docs/` is part of the skeleton, as the structure guide and the manifest do

---

## [0.1.0] - 2026-12-01

### ✨ Added

#### derive_library_names

* `derive_name_tokens(folder_name)` — turns the name of a library folder (`simplibs-text-case`) into the three shapes of its name: `NAME`, `IMPORT` and `UPPER`

#### scaffold_library

* `plan_scaffold(folder_name, year, templates_root=None)` — builds the plan of a new library: its folders and the content of its files
* `scaffold_library(folder, *, force=False, dry_run=False, year=None, templates_root=None)` — makes the files of a new library in a folder; a file that exists is skipped unless `force` is given
* `write_scaffold(root, plan, *, force=False, dry_run=False)` — writes a plan into a folder; nothing is written when a path of the plan clashes with the disk
* `ScaffoldPlan`, `ScaffoldReport` — the types of the plan and of the report (the folders and files that were created, overwritten or skipped)

#### check_library

* `check_library(folder, *, templates_root=None)` — runs the eleven checks on the folder of a library and returns the findings; nothing is changed
* `Finding` — one thing that is not ready: its `id`, its `check`, its `path` and a `message`
* The checks: `missing-file`, `file-differs`, `namespace-init`, `token-left`, `todo-left`, `comment-left`, `placeholder-left`, `version-differs`, `python-differs`, `license-year-differs`, `link-broken`
* Rules `[[tool.simplibs-guide.check.ignore]]` in `pyproject.toml` — leave files out of the checks of a text, each with a `reason` and, if needed, `checks`; a rule that matches no file is a finding (`ignore-unused`)

#### archive_library

* `archive_folder(folder, *, output=None, dry_run=False)` — packs a folder into a zip without what git leaves out, or only lists what would be packed
* `ArchiveReport` — the type of the report: the folder, the zip, the files, whether it was written and its size in KB, rounded up
* `collect_archive_files(folder)` — the walk of the zip: the files that a zip would hold, relative to the folder and in a fixed order; the package `logic/archive_library` exports it (the root does not), and `create_batch` packs with it too, so the lists of what is left out stay in one place
* What a zip leaves out: `_old/` at any depth, and, in the root only, `__DOC__/`, `dist/`, `build/`, the six tools by their whole names and the files that fit `*_batch.txt`

#### pack_and_unpack_batches

* `plan_batch(text, *, allowed_roots=())` — cuts a batch (one text, every file starts with a line `# >>> relative/path`) into the files it holds; a wrong path stops everything
* `write_batch(root, plan, *, dry_run=False)` — writes the files of a plan into a folder
* `create_files(folder, batch, *, dry_run=False, allowed_roots=())` — reads a batch file and makes its files in a folder; the batch is always named, and a relative name is taken from where the caller stands
* `BatchReport` — the type of the report: the folder, the files, which of them were overwritten, and whether they were written
* `create_batch(folder, *, output=None, dry_run=False, max_depth=None)` — packs the text files of a folder into one batch, the reverse of `create_files`; the batch goes to the current folder, as `simplibs-text_batch.txt` for the folder `simplibs-text`, a file that is not text or has a line `# >>> ` is left out and named with its reason
* `create_bare_batch(folder, *, output=None, dry_run=False, max_depth=None)` — packs only the Python code of a folder into one batch, without comment lines, docstrings and design notes, to be read and never to make files from; `simplibs-text_bare_batch.txt` for the folder `simplibs-text`
* `BatchBuildReport` — the type of their report: the folder, the batch, the packed files, the files that were left out with the reason, whether it was written and its size in KB

#### cli

* `simplibs-guide new [folder] [--yes] [--dry-run] [--force]` — makes the files of a new library; the name of the folder is the name of the library
* `simplibs-guide check [folder]` — lists what is not ready for the upload; the exit code is `1` when something is found
* `simplibs-guide zip [folder] [--output OUTPUT] [--dry-run]` — packs a folder into a zip without what git leaves out
* `simplibs-guide create-files BATCH [--folder FOLDER] [--only FOLDER] [--dry-run]` — makes the files of a batch; the batch is always named
* `simplibs-guide create-batch [folder] [--output OUTPUT] [--max-depth N] [--dry-run]` — packs the text files of a folder into one batch
* `simplibs-guide create-bare-batch [folder] [--output OUTPUT] [--max-depth N] [--dry-run]` — packs only the Python code of a folder into one batch, without comments, docstrings and design notes, to be read
* `python -m simplibs.guide` — the same command as `simplibs-guide`; a closed pipe ends it with the exit code `1` and without a traceback

#### templates

* `MANIFEST.toml` — the list of the files of the skeleton of a library with the kind of each (`copy`, `tokens`, `fill`, `empty`), which the generator and the check both read
* The templates of the skeleton — `pyproject.toml`, `README.md`, `CHANGELOG.md`, `LICENSE`, `.gitignore`, `.gitattributes`, `tests.yml`, `__init__.py` and the two tests that every library has
* The six tools that every library carries in `__DOC__/_tools/`: the scripts `_create_files.py`, `_create_code_zip.py`, `_create_batch.py`, `_create_bare_batch.py` and `_fix_line_endings.py`, and the batch template `_create_files_batch.txt` with a trial entry; each script is one file with only the standard library, and a script and its command make the same result
* The `.gitignore` leaves out `/__DOC__/` (the folder in the root only), `_old/` (a copy while working, at any depth), the six tools by their whole names and `/*_batch.txt`; the library `simplibs-guide` keeps its three zips with a `.gitignore` of its own in `docs/zips/`
* The block `ABOUT_SIMPLIBS.md` for the end of the main README

#### Exceptions

* The library defines one error of its own, `GuideError`, a plain error with the parts `error_name`, `what`, `value`, `expected` and `how_to_fix`; it stands before `simplibs-exception` and does not use it
* Error names: `GUIDE_ARCHIVE_FOLDER_MISSING_ERROR`, `GUIDE_ARCHIVE_OUTPUT_IS_FOLDER_ERROR`, `GUIDE_BATCH_MISSING_ERROR`, `GUIDE_BATCH_UNREADABLE_ERROR`, `GUIDE_BATCH_EMPTY_ERROR`, `GUIDE_BATCH_PATH_INVALID_ERROR`, `GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR`, `GUIDE_BATCH_DUPLICATE_PATH_ERROR`, `GUIDE_BATCH_WRITE_FAILED_ERROR`, `GUIDE_BATCH_FOLDER_MISSING_ERROR`, `GUIDE_BATCH_OUTPUT_IS_FOLDER_ERROR`, `GUIDE_BATCH_MAX_DEPTH_INVALID_ERROR`, `GUIDE_BATCH_NOTHING_TO_PACK_ERROR`, `GUIDE_CHECK_FOLDER_MISSING_ERROR`, `GUIDE_CHECK_IGNORE_INVALID_ERROR`, `GUIDE_MANIFEST_MISSING_ERROR`, `GUIDE_MANIFEST_UNREADABLE_ERROR`, `GUIDE_MANIFEST_ENTRY_ERROR`, `GUIDE_MANIFEST_TEMPLATE_MISSING_ERROR`, `GUIDE_NAMES_MISSING_PREFIX_ERROR`, `GUIDE_NAMES_INVALID_NAME_ERROR`, `GUIDE_NAMES_KEYWORD_NAME_ERROR`, `GUIDE_SCAFFOLD_UNKNOWN_TOKEN_ERROR`, `GUIDE_SCAFFOLD_ABOUT_MISSING_ERROR`, `GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR`, `GUIDE_SCAFFOLD_WRITE_FAILED_ERROR`

#### Typing

* `py.typed` marker — the package ships its type information (declared in `package-data`, so it is part of the built wheel)

#### Documentation

* Main `README.md` with a quick start in four levels, the package structure, a quick reference and the table of error names
* Detailed references in `docs/src/`: `README_GUIDE_CLI` (the command), `README_GUIDE_EXCEPTIONS` (the error), `README_GUIDE_SCAFFOLD_LIBRARY` (the generator), `README_GUIDE_CHECK_LIBRARY` (the checks and the rules), `README_GUIDE_ARCHIVE_LIBRARY` (the zip), `README_GUIDE_PACK_AND_UNPACK_BATCHES` (the batch) and `README_GUIDE_DERIVE_LIBRARY_NAMES` (the shapes of a name)
* The guides of the system in `docs/`: the code, the tests, the READMEs, the structure of a library, the release, the workflow and the collaboration, with an index (`README_GUIDE.md`, `README_GUIDE_INDEX.md`)
* The three sets of the guide in `docs/zips/` — `guide-set-code.zip`, `guide-set-tests.zip` and `guide-set-docs.zip`, one for each thread of a library, with `START_HERE.md` in each, the script `_create_guide_sets.py` that makes them (`--check` says whether they are stale) and `README_ZIPS.md`

#### Tests & CI

* Test suite with 100 % coverage
* GitHub Actions workflow (`.github/workflows/tests.yml`) running the test suite with coverage on Linux, Windows and macOS with Python 3.11, 3.12, 3.13 and 3.14, and a `tests` badge in the README
* `dev` extra: `pytest>=9.0` and `pytest-cov>=5.0`

#### Dependencies

* None — the library has no runtime dependency (`dependencies = []`)

---

## Legend

* 🔄 **Changed** — modifications to existing functionality
* ✨ **Added** — new features and components
* 🐛 **Fixed** — bug fixes
* 📋 **Improved** — enhancements to existing features
* ⚠️ **Deprecated** — deprecated functionality (not used yet in this project)
* 🗑️ **Removed** — removed functionality (not used yet in this project)
