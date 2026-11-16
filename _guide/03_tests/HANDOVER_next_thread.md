# Handover: the guide for simplibs tests, state after the CSS pilot

Read this first in a new thread. It is written so that nothing has to be re-discovered.

## 1. What exists

The guide has been written in five rounds and lives in the author's `docs/` folder:

| Where | What |
|---|---|
| `docs/tests/README_GUIDE_TESTS.md` | hub: purpose, layout of `tests/`, 10 principles, conventions C1–C8, "what is under test, what tests it", coverage, checklist |
| `docs/tests/README_GUIDE_TESTS_EXCEPTION_FUNCTION.md` | `assert_exception_function`, rules R1–R8, traps of the comparison |
| `docs/tests/sections/section_testing_tools.md` | catalog of the other testing tools |
| `docs/tests/sections/section_testing_recipes.md` | recipes per kind of code, summary tests, tests of tools, gotchas |
| `docs/tests/sections/section_testing_setup.md` | `pyproject` test part, `py.typed`, `conftest`, `tests.yml`, badges |
| `docs/README_GUIDE_WORKFLOW.md` | batches, patches, order of a build, what a reply contains |
| `docs/tests/templates/` | `conftest`, `test_public_api`, `test_architecture`, `TESTS_BRIEF` |
| `docs/structure/templates/`, `docs/structure/tools/` | `pyproject_tests.toml.tmpl`, `tests.yml.tmpl`, `create_files.template.py`, `patch.template.py` |

The files were created in a flat layout and moved by the author, so **their relative links are now wrong** (see 4). Two template files have typos in their names:
`conftes.py.tmpl` and `test_architectur.py.tmpl`.

## 2. The pilot (library `simplibs-extractor-css`)

* 66 files were generated (63 test files, `conftest.py`, `pyproject.toml`, `tests.yml`) from the guide, a brief and the code only.
* **First real run (Windows, Python 3.11.9): 763 passed, 0 failed, coverage 99.86 %.** `fail_under = 100` works with `pytest-cov` (the run ended with "Coverage failure ... fail-under=100").
* The only gap was one branch in `logic/_helpers/build_outline.py` (41->43: a mark other than `}` inside an SCSS interpolation). `patch_css_tests_1.py` adds the test; after it the suite should be at 100 %.
* Confirmed by the run: `assert_action` (also with `deep_check=False` on chains and with `invalid_init_params`), `assert_profile`, the plain `is_valid` tables for rule instances, `test_architecture.py` from the template, `test_public_api.py` with a `DOMAINS` table.
* Still unconfirmed: the GitHub Actions run (`checkout@v7`, `setup-python@v6`, Python 3.14 in the matrix) and whether the entry-point test was skipped or run.

## 3. What the pilot taught: edits to make in the guide (round 6)

**Hub (`README_GUIDE_TESTS.md`)**
1. C4: a refusal produced by `@validate_call` / `@validate_dataclass` is asserted by **class only** (`ValidationError`); the card name belongs to the validate library and is pinned there.
2. The table "what is under test": add rows for a **rule instance built from rule classes and operators** (behavior table, no contract tool), **code that warns** (plain `pytest`, see recipes) and **registration into another library's registries** (plain `pytest` with an isolating fixture).
3. Status line: pilot done. Open questions: remove what was settled; add "the registry fixture reaches into a private module of another library (`simplibs.extractor.registry._helpers`); ask that library for a public test helper".

**Recipes**
4. New recipe **Warnings**: `pytest.warns(UserWarning, match=...)`; "no warning" with `warnings.catch_warnings()` + `simplefilter("error")`; silence them inside a loop with `simplefilter("ignore")`; `record=True` to check count and order; the stack level is not pinned.
5. New recipe **Offsets and spans**: assert the **sliced text** (`text[start:end] == " /* x */"`), not hand-counted numbers; numbers only as a few anchors. About fifteen expectations in the pilot were wrong because of hand counting, none because of the code.
6. The kinds table: add **rule instance from operators** (behavior table plus a "is the union of its parts" differential test), **function that warns on damaged input**, **add-on registration** (`register_all`: returns the keys, registers, idempotent, replaced by default, conflict errors with `error_name`, entry point test that skips with a reason when the package is not installed).
7. "Beside the tool": the seeded sample set for the "gives what the function gives" test is a **session fixture in `conftest.py`** when several files use it; a fixture used by one file stays in that file (the registry fixture lives in `test_register_all.py`).
8. Public API test: add the **`DOMAINS` table** (`__all__` of sub-packages) and the identity checks root versus sub-package.

**Tools catalog**
9. `assert_rule_contract`: for a **`Rule` class**; an instance composed from rule classes with operators gets a behavior table.
10. `assert_action`: add the real preset-chain and options example (`deep_check=False`, `invalid_init_params=[((), {"option": 5})]`), marked as confirmed.
11. `assert_profile`: replace the "unused so far" card with a real example (the CSS profiles).

**Setup and workflow**
12. Setup: `fail_under` is confirmed locally; the `conftest` menu gets **block F, shared seeded test data**; the template conftest gets the same block.
13. Workflow: the sandbox can run pure-logic tests with **shims of the dependencies and a stub of pytest** (and measure line coverage with the standard library `trace`); say what was measured and that branch coverage and real tools were not.
14. Templates: `test_public_api` gets the `DOMAINS` skeleton; the brief gets a line "registries of another library this library registers into".

## 4. Links after the move to the new layout

Every link in the guide documents must be rewritten for the new folders (for example from `sections/` to the hub it is `../README_GUIDE_TESTS.md`; to the structure templates it is `../../structure/templates/...`). The cleanest way is one script that rewrites each link by the target's file name and then **checks that every link target and anchor exists** (the guide has no link checker yet).
Open: where `README_GUIDE.md` and `README_GUIDE_MAIN_README.md` now live (several documents link to them).

## 5. Next steps, in this order

1. Apply `patch_css_tests_1.py`, rerun the suite, confirm 100 %.
2. Run the CI (push the pilot library) and report the result.
3. Round 6: rewrite links, fix template names, apply edits 1–14 **against the author's current files** (not against the older versions in the history).
4. Second pilot in a fresh thread with only the guide, the brief and the code of `simplibs-extractor-html` (or `-python` for a blind comparison with the author's own tests) to see whether the guide alone is enough.

## 6. Working agreements (what made the flow efficient)

* The AI asks as: question, options, recommendation; the author approves or proposes something else.
* Old material is inspiration, not law; if something from it is needed, say so, and the author moves it.
* Files go out as marker batches or patch scripts, never as rewritten files; every batch is checked in the sandbox as far as it can be (compile, markers, patches, anchors) and the reply says what was not verified.
* The author's own run is the verification; failures are returned in full.

## 7. What to upload in a new thread

1. The whole `docs/` folder as a zip (the guide as it is now).
2. This handover.
3. For round 6: nothing else. For the second pilot: the brief and `src/` of one library.

Keep one task per thread and ask for patches. A long thread is re-read on every message, which is what uses up the budget.
