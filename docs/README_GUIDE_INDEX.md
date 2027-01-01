# 🗺️ Guide: Index of the guides

Status: 🟡 **derived**. This page is an index, not a guide. Each line states one rule in a sentence and points to the place that explains it, with its *why* and its *when not*. Where this page and a guide differ, **the guide wins**, and this page is corrected.

The sentences are short, so they sound firmer than the guides: read them as the defaults that have worked.

Use it to find the right place quickly, or to give an assistant an orientation next to a guide, never instead of one: a shortened rule loses its reasons first. Which guide goes into which thread is in [guide › A library in three threads](README_GUIDE.md#a-library-in-three-threads).

## 🧭 Table of Contents

* [Code: the ideas](#code-the-ideas)
* [Code: files and folders](#code-files-and-folders)
* [Code: imports, functions, classes](#code-imports-functions-classes)
* [Code: validation and exceptions](#code-validation-and-exceptions)
* [Code: definition elements, `__init__.py`, notes, naming, speed](#code-definition-elements-__init__py-notes-naming-speed)
* [Repository and files](#repository-and-files)
* [Release](#release)
* [Tests](#tests)
* [READMEs](#readmes)
* [Working together](#working-together)
* [Where things live](#where-things-live)

---

## Code: the ideas

* **Noise is the enemy**, so every element that does not help the reader is removed. [code 1.1](code/README_GUIDE_CODE.md#11-noise-is-the-enemy)
* **The structure is a map**: a file is named after its one logic, and the tree tells what the library holds. [code 1.2](code/README_GUIDE_CODE.md#12-the-structure-is-a-map)
* **Bricks and a drawer**: a useful brick is written once, tested once and lies where it can be reached. [code 1.3](code/README_GUIDE_CODE.md#13-bricks-and-a-drawer)
* **Code reads like a story**: names like sentences, numbered steps like headings, `_DESIGN_NOTES` like a footnote. [code 1.4](code/README_GUIDE_CODE.md#14-code-reads-like-a-story)
* **Fast debugging is the point**: small pieces and a short orchestrator point straight at the culprit. [code 1.5](code/README_GUIDE_CODE.md#15-fast-debugging-is-the-point)
* **A middle way, not a dogma**: over-splitting is noise too, and speed may justify a longer block. [code 1.7](code/README_GUIDE_CODE.md#17-a-middle-way-not-a-dogma)
* **Tests are a different category**, with their own rules about blank lines and repetition. [code 1.8](code/README_GUIDE_CODE.md#18-tests-are-a-different-category)
* Which practice serves which idea: [code 1.6](code/README_GUIDE_CODE.md#16-which-practice-serves-which-idea).

## Code: files and folders

* **One file, one main logic, named exactly after it.** [code 2.2](code/README_GUIDE_CODE.md#22-one-file-one-main-logic)
* **The case of a file name follows the name it holds**: functions `snake_case`, classes `PascalCase`, constants `UPPER_SNAKE`, raisers `raise_…`, validations `validate_…`, types `PascalCase`. [code 2.3](code/README_GUIDE_CODE.md#23-names-of-files-by-kind)
* **Folders have fixed meanings**: `logic/`, `actions/`, `rules/`, `annotations/`, `presets/`, `constants/`, `types/`, `base_class/`, `containers/`, `definitions/`, `protocols/`, `testing/`, `_helpers/`, `_validations/`, `_commons/`; helpers lie in folders of their kind: `_constants/`, `_types/`, `_tools/`, `_validations/`. [code 2.4](code/README_GUIDE_CODE.md#24-the-folders)
* **An underscore means: does not leave the parent folder.** It is used on files and folders at every level; a name without an underscore is used from outside its parent. [code 2.5](code/README_GUIDE_CODE.md#25-underscore-means-does-not-leave-the-parent-folder)
* **A brick lives in the lowest common ancestor of its users**, and moves up when another branch starts to use it; a function another domain uses is main logic in the root of its owner. [code 2.6](code/README_GUIDE_CODE.md#26-where-a-brick-lives)
* **Functions first, actions on top**: the logic lives once in a function, the action is a thin wrapper. [code 2.7](code/README_GUIDE_CODE.md#27-functions-first-actions-on-top)
* **Three blocks in every file**: imports, code, `_DESIGN_NOTES`; definition files have no notes. [code 3.1](code/README_GUIDE_CODE.md#31-three-blocks), [code 3.4](code/README_GUIDE_CODE.md#34-definition-files)
* **The notes describe the code as it is now**; history belongs to the CHANGELOG. [code 3.5](code/README_GUIDE_CODE.md#35-the-notes-describe-the-present)
* Levels of the libraries: [code 2.1](code/README_GUIDE_CODE.md#21-levels). Checklists: [code 2.8](code/README_GUIDE_CODE.md#28-checklist), [code 3.6](code/README_GUIDE_CODE.md#36-checklist).

## Code: imports, functions, classes

* **Relative inside the library, absolute for everything else**, absolute first. [code 4.1](code/README_GUIDE_CODE.md#41-relative-inside-the-library-absolute-for-everything-else)
* **One block with anchors** (`# Outers`, `# Inners`, `# Annotations`), no blank lines. [code 4.2](code/README_GUIDE_CODE.md#42-one-block-with-anchors)
* **One name per line**, and imports across folders go to the folder, not the file. [code 4.3](code/README_GUIDE_CODE.md#43-many-names-one-per-line), [code 4.4](code/README_GUIDE_CODE.md#44-across-folders-to-the-folder)
* **A circle of imports** is cut by structure, a mark or `TYPE_CHECKING`; a local import is the last resort, with a comment and a note. [code 4.5](code/README_GUIDE_CODE.md#45-when-two-files-need-each-other)
* **One parameter per line**, optional keyword-only ones after `*`. [code 5.1](code/README_GUIDE_CODE.md#51-the-signature)
* **A docstring has two worlds**: a short internal one, and an external one whose first sentence says everything. [code 5.2](code/README_GUIDE_CODE.md#52-the-docstring-two-worlds)
* **The body is numbered steps**, one comment above each, sub-numbers for branches. [code 5.3](code/README_GUIDE_CODE.md#53-the-body-numbered-steps)
* **A long branching function becomes an orchestrator** of small calls. [code 5.4](code/README_GUIDE_CODE.md#54-when-a-function-becomes-an-orchestrator)
* **One or two lines stay in the function that uses them.** [code 5.5](code/README_GUIDE_CODE.md#55-one-and-two-lines)
* **The class is a shop window**: constructor, interface and tiny methods; longer methods are functions in `_methods/`. [code 6.1](code/README_GUIDE_CODE.md#61-the-class-is-a-shop-window), [code 6.4](code/README_GUIDE_CODE.md#64-the-_methods-folder)
* **A flat MRO and plain functions** instead of mixins. [code 6.2](code/README_GUIDE_CODE.md#62-why-not-mixins)
* **`__slots__` by default** where it makes sense, section banners optional. [code 6.5](code/README_GUIDE_CODE.md#65-__slots__), [code 6.6](code/README_GUIDE_CODE.md#66-section-banners)
* Whole-class examples: [code/classes › A whole class](code/sections/section_code_classes.md#a-whole-class-parametercollector), [code/classes › Its `_methods/` folder](code/sections/section_code_classes.md#its-_methods-folder). Checklists: [code 4.6](code/README_GUIDE_CODE.md#46-checklist), [code 5.6](code/README_GUIDE_CODE.md#56-checklist), [code 6.7](code/README_GUIDE_CODE.md#67-checklist).

## Code: validation and exceptions

* **The outer code validates at the border, the inner code trusts.** [code 7.1](code/README_GUIDE_CODE.md#71-the-border)
* **Two ways to validate**: a fast chain of plain conditions, or `@validate_call` for anything more complex. [code 7.2](code/README_GUIDE_CODE.md#72-two-ways-to-validate), [code/validace › The fast path](code/sections/section_code_validation_exceptions.md#the-fast-path)
* **`_validate_call=False`** lets a trusted internal caller skip a second check. [code 7.3](code/README_GUIDE_CODE.md#73-_validate_callfalse), [code/validace › `@validate_call` and `_validate_call=False`](code/sections/section_code_validation_exceptions.md#validate_call-and-_validate_callfalse)
* **`raise_…` always raises, `validate_…` checks**, each in its own file in `_validations/`; with one condition the condition stands in the caller and a `raise_…` under it, with several conditions a chain with `validate_…` under it (a recommendation; `validate_…` may also stand alone). [code 7.4](code/README_GUIDE_CODE.md#74-raise_-and-validate_), [code/validace › A `raise_…` function](code/sections/section_code_validation_exceptions.md#a-raise_-function), [code/validace › A `validate_…` function](code/sections/section_code_validation_exceptions.md#a-validate_-function), [code/validace › Where the condition stands](code/sections/section_code_validation_exceptions.md#where-the-condition-stands)
* **An error is a friend**: the fullest sensible error card is the norm. [code 7.5](code/README_GUIDE_CODE.md#75-the-error-is-a-friend), [code/validace › The error card](code/sections/section_code_validation_exceptions.md#the-error-card)
* **Raise through `simplibs-exception`**; `ParamError` is by far the most common. [code 7.6](code/README_GUIDE_CODE.md#76-which-exception), [code/validace › Which exception](code/sections/section_code_validation_exceptions.md#which-exception), [code/validace › `exception=`: a class or a caught error](code/sections/section_code_validation_exceptions.md#exception-a-class-or-a-caught-error)
* **A mark of the library** is a suggestion: its own, the one of the library it extends, or none. Where there is one, it goes into the cards, to the decorators that validate for it and to the actions. [code 7.6](code/README_GUIDE_CODE.md#76-which-exception), [code 8.3](code/README_GUIDE_CODE.md#83-actions)
* **`error_name` is a code**, usually `UPPER_SNAKE_CASE`; readability decides its parts. [code 7.7](code/README_GUIDE_CODE.md#77-error_name)
* Checklist: [code 7.8](code/README_GUIDE_CODE.md#78-checklist).

## Code: definition elements, `__init__.py`, notes, naming, speed

* **Rule**: a class with `is_valid`, `describe`, `build_exception`; the same code is a check, an annotation and a pipeline gate. [code 8.1](code/README_GUIDE_CODE.md#81-rules), [code/design-notes › A rule](code/sections/section_code_design_notes.md#a-rule)
* **Annotations only for what a plain type cannot say.** [code 8.2](code/README_GUIDE_CODE.md#82-annotations)
* **Actions are thin wrappers**; when it is unclear which parameter should flow, build both variants and name them well. [code 8.3](code/README_GUIDE_CODE.md#83-actions), [code/design-notes › An action](code/sections/section_code_design_notes.md#an-action)
* **Presets and constants**: `UPPER_SNAKE_CASE`, typed `Final`. [code 8.4](code/README_GUIDE_CODE.md#84-presets-and-constants), [code/design-notes › A constant and a preset](code/sections/section_code_design_notes.md#a-constant-and-a-preset)
* **A sub-package has plain re-imports and no `__all__`**; `__all__` only in the root and in standalone domains. [code 9.1](code/README_GUIDE_CODE.md#91-a-sub-package-plain-imports), [code 9.2](code/README_GUIDE_CODE.md#92-__all__-only-at-the-root-and-in-standalone-domains)
* **The root exports functions and types**, not domains with their own `__all__`. [code 9.3](code/README_GUIDE_CODE.md#93-what-the-root-exports)
* **`__init__.py` notes have a fixed shape**, including a registry of everything inside. [code 9.4](code/README_GUIDE_CODE.md#94-the-notes-of-an-__init__py), [code/design-notes › The notes of an `__init__.py`](code/sections/section_code_design_notes.md#the-notes-of-an-__init__py)
* **`_DESIGN_NOTES` is a cover letter**: only the title and `## Purpose` are fixed, and the notes grow with the code. [code 10](code/README_GUIDE_CODE.md#10-_design_notes), [code 10.1](code/README_GUIDE_CODE.md#101-the-shape), [code 10.4](code/README_GUIDE_CODE.md#104-they-are-kept-up)
* **Names pass the test of use**: read at the call site, they should read like a sentence. [code 11.1](code/README_GUIDE_CODE.md#111-the-test-of-use)
* **Prefixes say what a function does** (`is_`, `has_`, `raise_`, `validate_`, `to_`, `build_`). [code 11.3](code/README_GUIDE_CODE.md#113-prefixes-that-say-what-a-function-does)
* **A folder name lets the reader guess what is inside without opening it**: one short word where the context says the rest, two or three words for a kind of thing or where the context does not (`base_class/`, `check_library/`). [code 11.5](code/README_GUIDE_CODE.md#115-names-of-folders)
* **Speed and readability have two costs**; where the call itself is the cost, a longer block is fine, and fast code stays readable. [code 12.1](code/README_GUIDE_CODE.md#121-two-costs), [code 12.2](code/README_GUIDE_CODE.md#122-the-levers), [code 12.3](code/README_GUIDE_CODE.md#123-fast-code-stays-readable)
* Working with an assistant: [code 13.1](code/README_GUIDE_CODE.md#131-what-to-hand-over), [code 13.2](code/README_GUIDE_CODE.md#132-how-to-point-at-code), [code 13.3](code/README_GUIDE_CODE.md#133-what-the-assistant-returns), [code 13.4](code/README_GUIDE_CODE.md#134-where-to-ask). Templates: [code 14.2](code/README_GUIDE_CODE.md#142-templates). Checklists: [code 8.5](code/README_GUIDE_CODE.md#85-checklist), [code 9.5](code/README_GUIDE_CODE.md#95-checklist), [code 14.1](code/README_GUIDE_CODE.md#141-before-code-is-handed-in).

---

## Repository and files

* **A finished library has ten items in its root.** [structure 1](structure/README_GUIDE_STRUCTURE.md#1-the-repository-at-a-glance), [structure › Every item in one table](structure/README_GUIDE_STRUCTURE.md#every-item-in-one-table)
* **One name, three shapes**: `NAME`, `IMPORT`, `UPPER`. [structure 2](structure/README_GUIDE_STRUCTURE.md#2-names-one-name-three-shapes), [structure › The rules of the name](structure/README_GUIDE_STRUCTURE.md#the-rules-of-the-name)
* **`src/simplibs/` has no `__init__.py`**: it is a shared namespace. [structure › Why `src/simplibs/` has no `__init__.py`](structure/README_GUIDE_STRUCTURE.md#why-srcsimplibs-has-no-__init__py)
* **Every file around the code is one of five kinds**: copy, tokens, fill, empty, made by itself. [structure 3](structure/README_GUIDE_STRUCTURE.md#3-five-kinds-of-file)
* **Template rules** (the `.tmpl` suffix, tokens only where replaced, `TODO(simplibs)` where the author writes). [structure › The rules of a template](structure/README_GUIDE_STRUCTURE.md#the-rules-of-a-template)
* **`.gitignore` and `.gitattributes` are identical in every library** (`eol=lf`). [structure 4.1](structure/README_GUIDE_STRUCTURE.md#41-gitignore), [structure 4.2](structure/README_GUIDE_STRUCTURE.md#42-gitattributes)
* **`LICENSE` year is the year of the first release** and does not change. [structure 4.3](structure/README_GUIDE_STRUCTURE.md#43-license)
* **`tests.yml` carries no name**; the Python matrix and `requires-python` change in one commit. [structure 4.4](structure/README_GUIDE_STRUCTURE.md#44-testsyml-and-the-tests-badge)
* **`pyproject.toml`: the author fills five places**; dependencies have a lower bound only. [structure 4.5](structure/README_GUIDE_STRUCTURE.md#45-pyprojecttoml), [structure › `dependencies`](structure/README_GUIDE_STRUCTURE.md#dependencies)
* **`CHANGELOG.md`**: one bullet, one line; five fixed sections in a first release. [structure 4.6](structure/README_GUIDE_STRUCTURE.md#46-changelogmd), [structure › The rules of the lines](structure/README_GUIDE_STRUCTURE.md#the-rules-of-the-lines), [structure › The five fixed sections](structure/README_GUIDE_STRUCTURE.md#the-five-fixed-sections)
* **`README.md`** is generated only as tokens and the About block; the rest is the author's. [structure 4.7](structure/README_GUIDE_STRUCTURE.md#47-readmemd)
* **`py.typed` works only when three things agree**: the file, `package-data` and the classifier. [structure 4.8](structure/README_GUIDE_STRUCTURE.md#48-srcsimplibsimport)
* **A new library starts with one test**, `test_public_api.py`. [structure 4.9](structure/README_GUIDE_STRUCTURE.md#49-tests)
* **`docs/`** is part of the skeleton, and git keeps the folder from the first helper README on. [structure 4.10](structure/README_GUIDE_STRUCTURE.md#410-docs)
* **What appears by itself is never committed**, and no secret belongs in the folder. [structure 5](structure/README_GUIDE_STRUCTURE.md#5-what-appears-by-itself), [structure › What never goes into the folder at all](structure/README_GUIDE_STRUCTURE.md#what-never-goes-into-the-folder-at-all)
* **A fact is decided in one place**; the others are derived or compared, and change in the same commit. [structure 7](structure/README_GUIDE_STRUCTURE.md#7-the-same-fact-in-several-places), [structure › The facts](structure/README_GUIDE_STRUCTURE.md#the-facts)
* Checklists: [structure › The skeleton is ready](structure/README_GUIDE_STRUCTURE.md#the-skeleton-is-ready), [structure › Ready for upload](structure/README_GUIDE_STRUCTURE.md#ready-for-upload).

## Release

* **Commit and push, tag, GitHub Release, build, then upload to PyPI last**; PyPI never takes a file back. [release 1](structure/README_GUIDE_RELEASE.md#1-the-order-and-why)
* **Token outside the project**, in a password manager. [release 2](structure/README_GUIDE_RELEASE.md#2-once-not-per-library)
* **First release**: clean `dist/`, `build/` and `*.egg-info` before building; check `py.typed` in the wheel. [release 3](structure/README_GUIDE_RELEASE.md#3-the-first-release), [release 3.3](structure/README_GUIDE_RELEASE.md#33-the-build), [release 3.5](structure/README_GUIDE_RELEASE.md#35-the-upload)
* **Every later release**: the version is the same in four places. [release 4](structure/README_GUIDE_RELEASE.md#4-every-later-release)
* **After the upload**, install in a fresh virtual environment. [release 5](structure/README_GUIDE_RELEASE.md#5-after-the-upload)
* Options not used: [release 6](structure/README_GUIDE_RELEASE.md#6-options-the-author-does-not-use). When something goes wrong: [release 7](structure/README_GUIDE_RELEASE.md#7-when-something-goes-wrong).

---

## Tests

* **`tests/` mirrors `src/`**, folder by folder, with `test_<file>.py`; no `__init__.py`. [tests › The layout of `tests/`](tests/README_GUIDE_TESTS.md#the-layout-of-tests)
* **What gets a test file**: every file with logic or a value; every raiser its own file. [tests › What gets a test file](tests/README_GUIDE_TESTS.md#what-gets-a-test-file)
* **Ten principles**, among them expected values as literals, one behaviour per test, a test that can fail, seeded determinism. [tests › The principles](tests/README_GUIDE_TESTS.md#the-principles)
* **Conventions C1–C8**: sentence names, no docstrings, `verbose=False`, class plus `error_name` never message text, 100 % line and branch, no `pragma: no cover` without a reason, timeouts. [tests › The conventions](tests/README_GUIDE_TESTS.md#the-conventions)
* **The tool follows the kind of code.** [tests › What is under test, what tests it](tests/README_GUIDE_TESTS.md#what-is-under-test-what-tests-it), [tests/tools › The shared contract](tests/sections/section_testing_tools.md#the-shared-contract), [tests/tools › Where the tools differ](tests/sections/section_testing_tools.md#where-the-tools-differ)
* **A raiser is tested with one `assert_exception_function` call** and the whole card pinned. [tests/exception-function › What one call does](tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md#what-one-call-does), [tests/exception-function › The shape of a raiser test](tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md#the-shape-of-a-raiser-test), [tests/exception-function › The rules](tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md#the-rules)
* **Cases go into tables**; what belongs in them: [tests/exception-function › What goes into the table of cases](tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md#what-goes-into-the-table-of-cases), [tests/recipes › Tables: how a test is written](tests/sections/section_testing_recipes.md#tables-how-a-test-is-written)
* **Recipes per kind of code**: [tests/recipes › What to cover, per kind of code](tests/sections/section_testing_recipes.md#what-to-cover-per-kind-of-code), [tests/recipes › Warnings](tests/sections/section_testing_recipes.md#warnings), [tests/recipes › Offsets and spans](tests/sections/section_testing_recipes.md#offsets-and-spans), [tests/recipes › Environment and global state](tests/sections/section_testing_recipes.md#environment-and-global-state), [tests/recipes › Platforms and the file system](tests/sections/section_testing_recipes.md#platforms-and-the-file-system), [tests/recipes › Threads, async tasks and context variables](tests/sections/section_testing_recipes.md#threads-async-tasks-and-context-variables)
* **Summary tests**: `test_public_api.py` and `test_architecture.py`. [tests/recipes › Summary tests](tests/sections/section_testing_recipes.md#summary-tests), [tests/setup › The two files every library has](tests/sections/section_testing_setup.md#the-two-files-every-library-has)
* **Verifying the tests**, and the gotchas found in practice: [tests/recipes › Verifying the tests](tests/sections/section_testing_recipes.md#verifying-the-tests), [tests/recipes › Gotchas found in practice](tests/sections/section_testing_recipes.md#gotchas-found-in-practice)
* **Setup and CI**: [tests/setup › `pyproject.toml`](tests/sections/section_testing_setup.md#pyprojecttoml), [tests/setup › `conftest.py`](tests/sections/section_testing_setup.md#conftestpy), [tests/setup › CI: `tests.yml`](tests/sections/section_testing_setup.md#ci-testsyml), [tests/setup › Running the tests locally](tests/sections/section_testing_setup.md#running-the-tests-locally)
* Coverage and checklists: [tests › Coverage](tests/README_GUIDE_TESTS.md#coverage), [tests › Checklist before the tests are done](tests/README_GUIDE_TESTS.md#checklist-before-the-tests-are-done), [tests/exception-function › Checklist for a raiser test](tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md#checklist-for-a-raiser-test), [tests/setup › Checklist for a new library](tests/sections/section_testing_setup.md#checklist-for-a-new-library)

---

## READMEs

* **Main README**: four ground rules (full URLs, four badges, a pasted About block, stable headings). [README-main › The four ground rules](readme/README_GUIDE_MAIN_README.md#the-four-ground-rules)
* **Fixed skeleton**: promise, introduction, snippet, Core Philosophy, Installation, Quick Start, Architecture, domains, Exceptions, Related libraries. [README-main › The skeleton](readme/README_GUIDE_MAIN_README.md#the-skeleton)
* **Domains come in two shapes**; the library keeps one. [README-main › Domain sections: two shapes](readme/README_GUIDE_MAIN_README.md#domain-sections-two-shapes), [README-main › Standard domain names](readme/README_GUIDE_MAIN_README.md#standard-domain-names), [README-main › Three kinds of library](readme/README_GUIDE_MAIN_README.md#three-kinds-of-library)
* **Every error is listed, and a warning is not an exception.** [README-main › 17. ⚠️ Exceptions](readme/README_GUIDE_MAIN_README.md#17-️-exceptions)
* **Why, not only what; every number is checked against the code.** [README-main › How the text is written](readme/README_GUIDE_MAIN_README.md#how-the-text-is-written), [README-main › Checklist](readme/README_GUIDE_MAIN_README.md#checklist)
* **Helper READMEs mirror the code tree**; private and merely grouping folders have none. [README-helper › The mirror principle](readme/README_GUIDE_HELPER_READMES.md#the-mirror-principle), [README-helper › Four situations](readme/README_GUIDE_HELPER_READMES.md#four-situations), [README-helper › Names](readme/README_GUIDE_HELPER_READMES.md#names)
* **Cards with contents** for domains, a page of its own for a distinctive element. [README-helper › The skeleton](readme/README_GUIDE_HELPER_READMES.md#the-skeleton), [README-helper › The full card](readme/README_GUIDE_HELPER_READMES.md#the-full-card), [README-helper › The variants of the card](readme/README_GUIDE_HELPER_READMES.md#the-variants-of-the-card), [README-helper › The README of a single element](readme/README_GUIDE_HELPER_READMES.md#the-readme-of-a-single-element), [README-helper › The overview README](readme/README_GUIDE_HELPER_READMES.md#the-overview-readme)
* **Examples show results** (`# -> value`, `# -> raises: why`) and run as written. [README-helper › Example conventions](readme/README_GUIDE_HELPER_READMES.md#example-conventions)
* **Written from the lowest layer up, the main README last.** [README-helper › Order of writing and the checks](readme/README_GUIDE_HELPER_READMES.md#order-of-writing-and-the-checks)
* Checklist: [README-helper › Checklist](readme/README_GUIDE_HELPER_READMES.md#checklist).

## Working together

* **A thread has one purpose**, a first message and a hand-over. [collaboration › The start of a thread](collaboration/README_GUIDE_COLLABORATION.md#the-start-of-a-thread), [collaboration › The end of a thread: the hand-over](collaboration/README_GUIDE_COLLABORATION.md#the-end-of-a-thread-the-hand-over), [collaboration › Threads of a new library](collaboration/README_GUIDE_COLLABORATION.md#threads-of-a-new-library)
* **Clear fixes are made and listed; changes of meaning are asked first.** [collaboration › What needs a talk](collaboration/README_GUIDE_COLLABORATION.md#what-needs-a-talk-and-what-does-not)
* **One thing at a time**, and in an ordinary talk at most one question per reply. [collaboration › One thing at a time](collaboration/README_GUIDE_COLLABORATION.md#one-thing-at-a-time)
* **Before a larger change:** analysis, a write-up with the open decisions and their options, agreement, then the work in one go. [collaboration › Before a larger change](collaboration/README_GUIDE_COLLABORATION.md#before-a-larger-change-analysis-decisions-work)
* **A batch is agreed before it is made.** [collaboration › A batch is agreed before it is made](collaboration/README_GUIDE_COLLABORATION.md#a-batch-is-agreed-before-it-is-made)
* **A reply delivers the work in the form the author chose, with a full list of changes.** [collaboration › What a reply delivers](collaboration/README_GUIDE_COLLABORATION.md#what-a-reply-delivers), [workflow › What a reply contains](collaboration/README_GUIDE_WORKFLOW.md#what-a-reply-contains)
* **Numbers of batches and scripts never repeat.** [collaboration › Names that do not repeat](collaboration/README_GUIDE_COLLABORATION.md#names-that-do-not-repeat)
* **A report says what was seen and what was verified.** [collaboration › What was seen and what was not](collaboration/README_GUIDE_COLLABORATION.md#what-was-seen-and-what-was-not)
* **Usual forms: a batch with `# >>> path` markers, and an apply script** that matches each old text exactly once. [workflow › The batch: many files in one text](collaboration/README_GUIDE_WORKFLOW.md#the-batch-many-files-in-one-text), [workflow › The change: an apply script](collaboration/README_GUIDE_WORKFLOW.md#the-change-an-apply-script)
* **A build goes from the inside out**; the author's run is the verification. [workflow › The order of a build](collaboration/README_GUIDE_WORKFLOW.md#the-order-of-a-build), [workflow › The loop with a run on the author's machine](collaboration/README_GUIDE_WORKFLOW.md#the-loop-with-a-run-on-the-authors-machine), [workflow › What can and cannot be verified in the sandbox](collaboration/README_GUIDE_WORKFLOW.md#what-can-and-cannot-be-verified-in-the-sandbox)
* **A test is never weakened just to pass.** [workflow › When a test fails](collaboration/README_GUIDE_WORKFLOW.md#when-a-test-fails)
* Long work and breaks: [collaboration › Long work and breaks](collaboration/README_GUIDE_COLLABORATION.md#long-work-and-breaks). Checklist: [collaboration › Checklist](collaboration/README_GUIDE_COLLABORATION.md#checklist).

---

## Where things live

| What | Where |
|---|---|
| Code templates | `code/templates/` ([code 14.2](code/README_GUIDE_CODE.md#142-templates)) |
| Briefs | `CODE_BRIEF`, `TESTS_BRIEF`, `DOCS_BRIEF` in the `templates/` folders |
| Thread start and end | `collaboration/templates/` (`FIRST_MESSAGE`, `HANDOVER`) |
| Helper README card variants | `readme/templates/helper_readmes/CARD_VARIANTS.md.tmpl` |
| Apply script | `structure/templates/scripts/apply.py.tmpl` ([workflow › The change: an apply script](collaboration/README_GUIDE_WORKFLOW.md#the-change-an-apply-script)) |
| Apply script with moves and deletes | `structure/templates/scripts/apply_with_moves.py.tmpl` ([workflow › When files also move or go](collaboration/README_GUIDE_WORKFLOW.md#when-files-also-move-or-go)) |
| Real READMEs as examples | `readme/examples/` ([README-main › The examples](readme/README_GUIDE_MAIN_README.md#the-examples), [README-helper › The examples](readme/README_GUIDE_HELPER_READMES.md#the-examples)) |
| Open questions | the last section of each guide, for example [code › Open questions](code/README_GUIDE_CODE.md#open-questions), [structure 9](structure/README_GUIDE_STRUCTURE.md#9-open-questions), [tests › Open questions](tests/README_GUIDE_TESTS.md#open-questions), [README-helper › Open questions](readme/README_GUIDE_HELPER_READMES.md#open-questions) |
