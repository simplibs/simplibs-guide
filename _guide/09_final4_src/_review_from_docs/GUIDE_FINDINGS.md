# Findings from writing the docs of `simplibs-extractor-html` with the guide

Not part of the repository. Three lists: what to VERIFY in the library before upload, what looks like a quirk of the OUTPUT, and what the GUIDE did not decide.

## A. To verify before upload

1. **`register_all` raises.** The docstring says `StateError` (profile key taken) and `ParamError` (language suffix taken); the README of the extractor says the key case is
   `AlreadyExistsError` (`EXTRACTOR_PROFILE_EXISTS`). The docs follow the extractor README. (The same question as in `extractor-css`.)
2. **`ParamError` of `apply_to_html_blocks` has no name.** `raise_block_result_invalid` builds `ParamError(label=…, expected=…, value=…, problem=…, how_to_fix=…)` with no error name,
   while other libraries name every card (`EXTRACTOR_…`). The docs call it plain `ParamError`. Decide whether it should have a name.
3. **Three `CHECK` comments in `pyproject.toml`**: the first version of `simplibs-extractor` with `by_suffix`, and the versions of `simplibs-extractor-javascript`, `simplibs-extractor-css`
   and `simplibs-exception`.
4. **`partial`**: the notes of the code say the extractor calls a file with a warning `partial`; the README of the extractor does not mention the status. Repeated in the docs.
5. **`Profile` details used in the examples**: `.key`, `.steps` as a `suffix -> step` mapping (`HTML_PROFILES` examples index `steps[".html"]`, `[".jinja"]`, `[".j2"]`), `.output_name`;
   and `Profile.steps` being `None` for `html/data-all` (the docs only say "no steps").
6. **`int_positive` rejects `0`**, and `engine=None` is a `ValidationError` for the steps for templates (the docs say both).
7. **The examples that need `simplibs-text` and the two add-ons.** They were run against **stand-ins** (see C.9 of the CSS notes); `JS_CLEAN` / `JS_NO_IMPORTS` were stand-ins written from
   the one example in the README of the JavaScript add-on. The examples in PRESETS (and the one in ACTIONS that names `JS_CLEAN`) depend on them. Run
   `python _review/verify_readme_examples.py README.md docs` with the real libraries.
8. **`HTML_PROFILES` order** is by the name of the constant (django, html, jinja), not by key. The docs say so; the CSS docs say "alphabetical", which is true there.
9. **The anchors** `⚙️`, `🛠️`, `🏷️`, `⚠️` — see the CSS notes; run `check_links.py` once.
10. **`constants` and `annotations` are public by import path only**: no `__all__`, `TemplateEngine` is exported from the root, the constants are not.

## B. A quirk of the output worth a look

* `html_clean_steps(None)('<script>\n  var a = 1; // n\n</script>\n')` gives `'<script>  var a = 1;\n</script>\n'`: the line break after `<script>` is lost, because the cleaning of
  `simplibs-text` trims the blank lines at the **start** of the block, and `apply_to_html_blocks` puts the result back as it is. The page is still valid, but the code starts on
  the line of the tag. If it is not wanted, `apply_to_html_blocks` could keep the first line break of the content. Documented in LOGIC as a 💡; remove the note if you change it.
  (Confirm with the real `JS_CLEAN` — it is a stand-in here.)
* `html/code-clean` and the like read `{# ... #}` only in files with a Jinja suffix; a Jinja project that keeps its templates in `.html` has to use the `jinja-` profiles. The docs
  explain it (PROFILES, "A note on why there are families"), but it may surprise a user who runs `html/code-clean` on such a project.

## C. What the guide left open (seen while writing)

1. **A sub-folder of a domain (`logic/templates/`)** has its own elements, so it got its own README (`docs/logic/README_EXTRACTOR_HTML_TEMPLATES.md`), next to LOGIC, not in an extra `templates/` folder.
   The guide does not say whether a mirror of one file needs its own folder.
2. **A function-valued preset** (`html_clean_steps(engine)`) is not a *Preset* in the sense of the guide's examples (objects built once). The page for it uses the function card.
3. **A family of profiles** (13) fits neither the card nor a single table: three tables, one for each family, and a "one page through each profile" section.
4. **An annotation page** for a library with one type (`TemplateEngine`) has no template; the card is a *Constant* card with a table of the two values.
5. **The main README**: with 9 domain sections, 30 constants and 13 profiles it has ~40 KB, far above the 20–27 KB the guide names for the newest ones. A table of constants could be reduced to the groups.
6. **Examples with `# -> ` on the line below a long call** (two-line calls) are used in the templates page; the verify script now reads them. The guide does not describe the form.
7. The earlier findings of the CSS notes (exceptions of a library with none, the standard headings, `describe()`, the warning convention) apply here too.
