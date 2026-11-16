"""Oprava testů simplibs-extractor po přidání `partial`, jazyků a `by_suffix`.

Spuštění: dej tento soubor do kořene knihovny (vedle složky `tests`) a spusť ho.

Co dělá:
1. Opraví 3 existující testy (`test_FileStatus`, `test_public_api`, `integration/test_partial_files`).
2. Sloučí 4 moje samostatné testovací soubory do zrcadlových míst (jak chce `test_architecture`):
   - tests/definitions/test_ExtractionResult_partial.py        -> tests/definitions/test_ExtractionResult.py
   - tests/logic/_helpers/test_process_source_partial.py       -> tests/logic/_helpers/test_process_source.py
   - tests/logic/report/test_format_summary_partial.py         -> tests/logic/report/test_format_summary.py
   - tests/logic/render/test_render_markdown_language.py       -> tests/logic/render/test_render_markdown.py
3. Po sloučení smaže ty čtyři samostatné soubory.

Každý soubor se mění jen tehdy, když sedí všechny hledané texty a žádný nový test nemá jméno, které už v cílovém
souboru je. Jinak se soubor nezmění a skript napíše proč. Jde pustit znovu: hotové soubory pozná.
"""

import ast
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parent


# ======================================================================
# Pomocné funkce
# ======================================================================
def read(path: Path) -> tuple[str, bool]:
    """Text souboru s koncem řádků \\n a informace, zda byl původně \\r\\n."""
    raw = path.read_bytes().decode("utf-8")
    return raw.replace("\r\n", "\n"), "\r\n" in raw


def write(path: Path, text: str, crlf: bool) -> None:
    path.write_bytes((text.replace("\n", "\r\n") if crlf else text).encode("utf-8"))


def edit_file(relative: str, pairs: list[tuple[str, str]]) -> str:
    path = ROOT / relative
    if not path.exists():
        print(f"  ! {relative}: soubor neexistuje")
        return "failed"
    text, crlf = read(path)
    if all(replace in text for _, replace in pairs):
        print(f"  = {relative}: už je upraveno")
        return "skipped"
    problems = [f"nalezeno {text.count(find)}× místo 1×: {find.strip().splitlines()[0][:70]}"
                for find, _ in pairs if text.count(find) != 1]
    if problems:
        print(f"  ! {relative}: NIC NEZMĚNĚNO")
        for problem in problems:
            print(f"      - {problem}")
        return "failed"
    for find, replace in pairs:
        text = text.replace(find, replace, 1)
    write(path, text, crlf)
    print(f"  + {relative}: upraveno ({len(pairs)} úprav)")
    return "done"


def imported_names(tree: ast.Module) -> set[str]:
    names: set[str] = set()
    for node in tree.body:
        if isinstance(node, ast.ImportFrom):
            names.update(alias.asname or alias.name for alias in node.names)
        elif isinstance(node, ast.Import):
            names.update((alias.asname or alias.name).split(".")[0] for alias in node.names)
    return names


def merge_tests(target: str, source: str, imports: list[tuple[str, list[str]]], block: str) -> str:
    """Připojí `block` na konec `target`, doplní chybějící importy a smaže `source`."""

    target_path, source_path = ROOT / target, ROOT / source
    if not target_path.exists():
        print(f"  ! {target}: soubor neexistuje")
        return "failed"

    text, crlf = read(target_path)
    new_names = re.findall(r"^def (test_\w+)", block, re.MULTILINE)

    # 1. Už sloučeno?
    if all(f"def {name}(" in text for name in new_names):
        print(f"  = {target}: už je sloučeno")
        if source_path.exists():
            source_path.unlink()
            print(f"      (smazán zbylý {source})")
        return "skipped"

    # 2. Žádné jméno nového testu nesmí v cíli už být (jinak by jeden test tiše přepsal druhý)
    tree = ast.parse(text)
    existing = {node.name for node in tree.body if isinstance(node, (ast.FunctionDef, ast.ClassDef))}
    clashes = sorted(set(new_names) & existing)
    if clashes:
        print(f"  ! {target}: NIC NEZMĚNĚNO, tato jména už v souboru jsou: {', '.join(clashes)}")
        return "failed"

    # 3. Chybějící importy (podle jmen, ne podle řádků)
    have = imported_names(tree)
    lines_to_add: list[str] = []
    for module, names in imports:
        missing = [name for name in names if name not in have]
        if not missing:
            continue
        lines_to_add.append(f"import {module}" if not names or names == [module] else f"from {module} import {', '.join(missing)}")

    if lines_to_add:
        last_import = max((node.end_lineno for node in tree.body if isinstance(node, (ast.Import, ast.ImportFrom))), default=0)
        lines = text.split("\n")
        lines[last_import:last_import] = lines_to_add
        text = "\n".join(lines)

    # 4. Připojit blok na konec
    text = text.rstrip("\n") + "\n\n\n" + block.strip("\n") + "\n"
    ast.parse(text)                                    # jistota, že soubor zůstal platný
    write(target_path, text, crlf)
    print(f"  + {target}: doplněno {len(new_names)} testů" + (f", importy: {len(lines_to_add)}" if lines_to_add else ""))

    # 5. Smazat samostatný soubor
    if source_path.exists():
        source_path.unlink()
        print(f"      (smazán {source})")
    return "done"


# ======================================================================
# 1. Úpravy existujících testů
# ======================================================================
FILE_STATUS = [
    ('''@pytest.mark.parametrize("value", ["ok", "skipped", "error"])''',
     '''@pytest.mark.parametrize("value", ["ok", "partial", "skipped", "error"])'''),
    ('''"""Valid file statuses ('ok', 'skipped', 'error') are accepted."""''',
     '''"""Valid file statuses ('ok', 'partial', 'skipped', 'error') are accepted."""'''),
    ('''def test_file_status_has_exactly_the_three_outcomes() -> None:''',
     '''def test_file_status_has_exactly_the_four_outcomes() -> None:'''),
    ('''is exactly ok / skipped / error (''', '''is exactly ok / partial / skipped / error ('''),
    ('''assert set(get_args(FileStatus)) == {"ok", "skipped", "error"}''',
     '''assert set(get_args(FileStatus)) == {"ok", "partial", "skipped", "error"}'''),
    ('''assert len(get_args(FileStatus)) == 3''', '''assert len(get_args(FileStatus)) == 4'''),
]

PUBLIC_API = [
    ('''    # Profiles and formats
''',
     '''    # Profiles, formats and languages
    "by_suffix", "get_language", "list_languages", "register_language",
'''),
    ('''assert len(extractor.__all__) == 27''', '''assert len(extractor.__all__) == 31'''),
    ('''"load_plugins", "expand_profile_keys", "estimate_tokens", "format_summary"]:''',
     '''"load_plugins", "expand_profile_keys", "estimate_tokens", "format_summary",
                 "by_suffix", "get_language", "list_languages", "register_language"]:'''),
]

PARTIAL_INTEGRATION = [
    ('''    assert result.bytes_in == len("good\\n") + len("odd\\n")''',
     '''    sizes = sum((project / "src" / name).stat().st_size for name in ("good.txt", "odd.txt"))
    assert result.bytes_in == sizes            # the size on disk: on Windows a text file is longer by its line endings'''),
]

# ======================================================================
# 2. Bloky ke sloučení
# ======================================================================
EXTRACTION_RESULT_BLOCK = '''
# ---------------------------------------------------------------- partial files

def test_partial_files_hold_the_partial_reports_in_order() -> None:
    result = _result("ok", "partial", "skipped", "partial", "error")
    assert [report.relative for report in result.partial_files] == ["f1.txt", "f3.txt"]


def test_partial_files_are_a_tuple_and_empty_without_files() -> None:
    assert isinstance(_result("partial").partial_files, tuple)
    assert _result().partial_files == ()


def test_the_other_groups_do_not_hold_partial_files() -> None:
    result = _result("partial")
    assert result.ok_files == result.skipped_files == result.error_files == ()


def test_the_groups_together_cover_every_file_once() -> None:
    result = _result("ok", "partial", "skipped", "error", "partial")
    groups = (result.ok_files, result.partial_files, result.skipped_files, result.error_files)
    assert sum(len(group) for group in groups) == len(result.files)


@pytest.mark.parametrize(
    "statuses, fatal, expected",
    [
        (("partial",), None, True),                 # a partial file is in the output
        (("partial", "partial"), None, True),
        (("ok", "partial"), None, True),
        (("partial", "skipped"), None, True),
        (("partial", "error"), None, False),        # one failure still fails the run
        (("partial",), "the run stopped", False),   # a fatal reason always wins
    ],
)
def test_success_with_partial_files(statuses, fatal, expected) -> None:
    assert _result(*statuses, fatal=fatal).success is expected
'''

PROCESS_SOURCE_BLOCK = '''
# ---------------------------------------------------------------- a warning makes the file partial

def _warns_with(message: str, category=UserWarning):
    """A step that cannot handle the file: it warns and returns the text as it got it."""

    def step(text):
        warnings.warn(message, category)
        return text

    return step


def test_a_step_that_warns_makes_the_file_partial(root, make_action) -> None:
    path = _write(root, "a.py", "x = 1\\n")
    profile = Profile("t", "warn", steps=make_action(_warns_with("not valid Python 3")))
    report, entry = process_source(path, _plan(root, profile=profile))
    assert report.status == "partial"
    assert report.reason == "not valid Python 3"


def test_a_partial_file_is_in_the_output(root, make_action) -> None:
    path = _write(root, "a.py", "x = 1\\n")
    profile = Profile("t", "warn", steps=make_action(_warns_with("w")))
    _, entry = process_source(path, _plan(root, profile=profile))
    assert entry == Entry("a.py", ".py", "x = 1\\n")


def test_a_partial_report_keeps_what_was_known_about_the_file(root, make_action) -> None:
    path = _write(root, "sub/a.py", "x = 1\\n")
    profile = Profile("t", "warn", steps=make_action(_warns_with("w")))
    report, _ = process_source(path, _plan(root, profile=profile))
    assert report.path == path
    assert report.relative == "sub/a.py"
    assert report.bytes_in == len("x = 1\\n")
    assert report.bytes_out == len("x = 1\\n")


def test_the_later_steps_of_a_chain_still_run(root, make_action) -> None:
    """A warning does not stop the pipeline: the next step gets the text and works on it."""
    path = _write(root, "a.py", "abc\\n")
    profile = Profile("t", "chain", steps=make_action(_warns_with("w"), name="First") >> make_action(str.upper, name="Second"))
    report, entry = process_source(path, _plan(root, profile=profile))
    assert report.status == "partial"
    assert entry.text == "ABC\\n"


def test_the_size_after_the_steps_is_counted_for_a_partial_file(root, make_action) -> None:
    path = _write(root, "a.txt", "hello\\n")

    def warns_and_grows(text):
        warnings.warn("grown")
        return text + "žž\\n"

    report, entry = process_source(path, _plan(root, profile=Profile("t", "grow", steps=make_action(warns_and_grows))))
    assert report.status == "partial"
    assert report.bytes_out == len("hello\\nžž\\n".encode("utf-8"))


def test_the_same_warning_twice_is_one_reason(root, make_action) -> None:
    path = _write(root, "a.py", "x\\n")

    def twice(text):
        warnings.warn("same")
        warnings.warn("same")
        return text

    report, _ = process_source(path, _plan(root, profile=Profile("t", "twice", steps=make_action(twice))))
    assert report.reason == "same"


def test_different_warnings_are_joined_in_the_order_they_came(root, make_action) -> None:
    path = _write(root, "a.py", "x\\n")

    def two(text):
        warnings.warn("first")
        warnings.warn("second")
        return text

    report, _ = process_source(path, _plan(root, profile=Profile("t", "two", steps=make_action(two))))
    assert report.reason == "first; second"


def test_a_long_warning_becomes_one_line(root, make_action) -> None:
    path = _write(root, "a.py", "x\\n")
    profile = Profile("t", "long", steps=make_action(_warns_with("first line\\n   second   line\\n")))
    report, _ = process_source(path, _plan(root, profile=profile))
    assert report.reason == "first line second line"
    assert "\\n" not in report.reason


@pytest.mark.parametrize("category", [DeprecationWarning, FutureWarning, RuntimeWarning, ResourceWarning])
def test_other_warning_categories_say_nothing_about_the_file(root, make_action, category) -> None:
    path = _write(root, "a.py", "x\\n")
    profile = Profile("t", "other", steps=make_action(_warns_with("about the code", category)))
    report, entry = process_source(path, _plan(root, profile=profile))
    assert report.status == "ok"
    assert report.reason is None
    assert entry is not None


def test_a_subclass_of_user_warning_counts(root, make_action) -> None:
    class SourceNotValid(UserWarning):
        pass

    path = _write(root, "a.py", "x\\n")
    profile = Profile("t", "sub", steps=make_action(_warns_with("custom", SourceNotValid)))
    report, _ = process_source(path, _plan(root, profile=profile))
    assert report.status == "partial"


def test_a_step_without_a_warning_leaves_the_file_ok(root, make_action) -> None:
    path = _write(root, "a.py", "x\\n")
    report, _ = process_source(path, _plan(root, profile=Profile("t", "up", steps=make_action(str.upper))))
    assert report.status == "ok"
    assert report.reason is None


def test_a_step_that_warns_and_then_raises_is_an_error(root, make_action) -> None:
    path = _write(root, "a.py", "x\\n")

    def both(text):
        warnings.warn("w")
        raise RuntimeError("boom")

    report, entry = process_source(path, _plan(root, profile=Profile("t", "both", steps=make_action(both))))
    assert entry is None
    assert report.status == "error"
    assert report.reason == "transform failed: RuntimeError: boom"


def test_the_warnings_settings_of_the_caller_come_back(root, make_action) -> None:
    path = _write(root, "a.py", "x\\n")
    profile = Profile("t", "warn", steps=make_action(_warns_with("w")))
    with warnings.catch_warnings():
        warnings.simplefilter("error")
        report, _ = process_source(path, _plan(root, profile=profile))
        assert report.status == "partial"          # even when warnings are errors outside
        with pytest.raises(UserWarning):
            warnings.warn("outside")               # and the filter of the caller is back afterwards
'''

FORMAT_SUMMARY_BLOCK = '''
# ---------------------------------------------------------------- partial files

def _partial_report(status: str, name: str, reason: str | None = None) -> FileReport:
    return FileReport(Path(name), name, status, reason)


def _partial_result(*reports: FileReport) -> ExtractionResult:
    return ExtractionResult(ExtractionConfig(source=Path("project")), "python/code-clean", Path("out.md"), files=reports)


def test_partial_files_have_their_place_in_the_counts() -> None:
    summary = format_summary(_partial_result(_partial_report("ok", "a"), _partial_report("partial", "b", "why"), _partial_report("skipped", "c", "r")))
    assert "  files  : 1 ok, 1 partial, 1 skipped, 0 errors" in summary


def test_partial_the_counts_line_is_the_old_one_without_a_partial_file() -> None:
    summary = format_summary(_partial_result(_partial_report("ok", "a"), _partial_report("skipped", "c", "r")))
    assert "  files  : 1 ok, 1 skipped, 0 errors" in summary
    assert "partial" not in summary


def test_a_partial_file_is_listed_with_its_reason() -> None:
    summary = format_summary(_partial_result(_partial_report("ok", "a"), _partial_report("partial", "src/old.py", "not valid Python 3")))
    assert "  partial: src/old.py (not valid Python 3)" in summary


def test_the_listing_is_errors_then_partial_then_skipped() -> None:
    summary = format_summary(_partial_result(
        _partial_report("skipped", "s", "r"),
        _partial_report("partial", "p", "r"),
        _partial_report("error", "e", "r"),
        _partial_report("ok", "a"),
    ))
    listed = [
        line.strip().split(":")[0].strip()
        for line in summary.splitlines()
        if line.strip().startswith(("error", "partial", "skipped"))
    ]
    assert listed == ["error", "partial", "skipped"]


def test_the_cap_covers_errors_partial_and_skipped_together() -> None:
    result = _partial_result(
        _partial_report("ok", "a"),
        _partial_report("skipped", "s", "r"),
        _partial_report("partial", "p", "r"),
        _partial_report("error", "e", "r"),
    )
    summary = format_summary(result, max_listed=2)
    assert "e (r)" in summary and "p (r)" in summary
    assert "s (r)" not in summary
    assert "1 ok, 1 partial, 1 skipped, 1 errors" in summary          # the counts stay complete


def test_a_run_with_only_partial_files_does_not_say_nothing_was_extracted() -> None:
    summary = format_summary(_partial_result(_partial_report("partial", "p", "r")))
    assert "nothing to extract" not in summary


def test_partial_a_run_with_only_skipped_files_still_says_so() -> None:
    summary = format_summary(_partial_result(_partial_report("skipped", "s", "r")))
    assert "nothing to extract" in summary
'''

RENDER_MARKDOWN_BLOCK = '''
# ---------------------------------------------------------------- the language of the fence comes from the registry

@pytest.fixture
def _restored_languages():
    """A language registered by a test must not leak into the next one."""
    saved = dict(LANGUAGE_REGISTRY)
    yield
    LANGUAGE_REGISTRY.clear()
    LANGUAGE_REGISTRY.update(saved)


def _render_language_entries(*entries: Entry) -> str:
    return render_markdown(list(entries), RenderContext("Title", Path("project"), "generic/all", False))


@pytest.mark.parametrize("suffix", [".mjs", ".cjs"])
def test_language_module_javascript_gets_the_javascript_fence(suffix) -> None:
    assert "```javascript" in _render_language_entries(Entry(f"a{suffix}", suffix, "export const a = 1;\\n"))


def test_language_a_registered_one_is_used_for_the_fence(_restored_languages) -> None:
    register_language(".lua", "lua")
    assert "```lua" in _render_language_entries(Entry("a.lua", ".lua", "print(1)\\n"))


def test_language_a_replaced_one_is_used_for_the_fence(_restored_languages) -> None:
    register_language(".py", "python3", replace_existing=True)
    assert "```python3" in _render_language_entries(Entry("a.py", ".py", "x = 1\\n"))


def test_language_an_unknown_suffix_is_written_as_it_is_without_the_dot() -> None:
    assert "```nothing" in _render_language_entries(Entry("a.nothing", ".nothing", "text\\n"))


def test_language_a_file_without_a_suffix_gets_a_plain_fence() -> None:
    assert "```\\nall:" in _render_language_entries(Entry("Makefile", "", "all:\\n"))
'''


# ======================================================================
# Provedení
# ======================================================================
def main() -> None:
    results = []
    print("Úpravy existujících testů:")
    results.append(edit_file("tests/annotations/test_FileStatus.py", FILE_STATUS))
    results.append(edit_file("tests/test_public_api.py", PUBLIC_API))
    results.append(edit_file("tests/integration/test_partial_files.py", PARTIAL_INTEGRATION))

    print("\nSloučení testů do zrcadlových souborů:")
    results.append(merge_tests(
        "tests/definitions/test_ExtractionResult.py", "tests/definitions/test_ExtractionResult_partial.py",
        [], EXTRACTION_RESULT_BLOCK))
    results.append(merge_tests(
        "tests/logic/_helpers/test_process_source.py", "tests/logic/_helpers/test_process_source_partial.py",
        [("warnings", ["warnings"])], PROCESS_SOURCE_BLOCK))
    results.append(merge_tests(
        "tests/logic/report/test_format_summary.py", "tests/logic/report/test_format_summary_partial.py",
        [("pathlib", ["Path"]),
         ("simplibs.extractor.definitions", ["ExtractionConfig", "ExtractionResult", "FileReport"]),
         ("simplibs.extractor.logic.report", ["format_summary"])],
        FORMAT_SUMMARY_BLOCK))
    results.append(merge_tests(
        "tests/logic/render/test_render_markdown.py", "tests/logic/render/test_render_markdown_language.py",
        [("pathlib", ["Path"]), ("pytest", ["pytest"]),
         ("simplibs.extractor.definitions", ["Entry"]),
         ("simplibs.extractor.logic.render", ["RenderContext", "render_markdown"]),
         ("simplibs.extractor.registry", ["register_language"]),
         ("simplibs.extractor.registry._helpers", ["LANGUAGE_REGISTRY"])],
        RENDER_MARKDOWN_BLOCK))

    print(f"\nHotovo: {results.count('done')} změněno, {results.count('skipped')} už bylo, {results.count('failed')} selhalo.")
    if "failed" in results:
        print("U souboru, který selhal, se nic nezměnilo. Pošli mi výpis.")


if __name__ == "__main__":
    main()
