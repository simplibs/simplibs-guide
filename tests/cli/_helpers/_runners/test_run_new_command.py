import argparse
import importlib
from pathlib import Path

import pytest

from simplibs.guide.cli._helpers._runners import run_new_command
from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.scaffold_library import ScaffoldReport


command_module = importlib.import_module("simplibs.guide.cli._helpers._runners.run_new_command")

CREATED: ScaffoldReport = {"folders": ["docs"], "created": ["README.md", "LICENSE"], "overwritten": [], "skipped": []}
NEXT = "Next: search the files for TODO(simplibs) and fill them in."
KEPT = "Files that exist were left as they are; --force overwrites them."


class Doubles:
    def __init__(self, report: ScaffoldReport, answer: bool) -> None:
        self.report = report
        self.answer = answer
        self.questions: list[str] = []
        self.scaffold_calls: list[tuple[Path, bool, bool]] = []

    def ask(self, question: str) -> bool:
        self.questions.append(question)
        return self.answer

    def scaffold(self, folder: Path, *, force: bool = False, dry_run: bool = False) -> ScaffoldReport:
        self.scaffold_calls.append((folder, force, dry_run))
        return self.report


@pytest.fixture
def doubles(monkeypatch: pytest.MonkeyPatch) -> Doubles:
    """The question and the writing replaced by doubles that remember how they were called."""
    double = Doubles(CREATED, True)
    monkeypatch.setattr(command_module, "ask_for_confirmation", double.ask)
    monkeypatch.setattr(command_module, "scaffold_library", double.scaffold)
    return double


def arguments_for(folder: Path | str, *, yes: bool = False, dry_run: bool = False, force: bool = False) -> argparse.Namespace:
    return argparse.Namespace(folder=str(folder), yes=yes, dry_run=dry_run, force=force)


def test_the_names_are_shown_then_the_question_is_asked_then_the_files_are_made_and_the_report_is_printed(
    tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]
) -> None:
    folder = tmp_path / "simplibs-demo-lib"

    code = run_new_command(arguments_for(folder))

    assert code == 0
    assert capsys.readouterr().out.split("\n") == [
        f"Library folder: {folder.resolve()}",
        "  NAME    demo-lib",
        "  IMPORT  demo_lib",
        "  UPPER   DEMO_LIB",
        "  folder made         docs",
        "  created             README.md",
        "  created             LICENSE",
        "Done: 2 files created, 0 overwritten, 0 skipped.",
        NEXT,
        "",
    ]
    assert doubles.questions == ["Make the files of the library here?"]
    assert doubles.scaffold_calls == [(folder.resolve(), False, False)]


def test_with_yes_the_question_is_not_asked(tmp_path: Path, doubles: Doubles) -> None:
    code = run_new_command(arguments_for(tmp_path / "simplibs-demo", yes=True))

    assert code == 0
    assert doubles.questions == []
    assert len(doubles.scaffold_calls) == 1


def test_with_a_dry_run_the_question_is_not_asked_and_nothing_is_written(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.report = {"folders": ["docs"], "created": ["README.md"], "overwritten": [], "skipped": []}

    code = run_new_command(arguments_for(tmp_path / "simplibs-demo", dry_run=True))

    out = capsys.readouterr().out
    assert code == 0
    assert doubles.questions == []
    assert doubles.scaffold_calls == [((tmp_path / "simplibs-demo").resolve(), False, True)]
    assert "  would create        README.md" in out
    assert "Dry run, nothing was written: 1 file created, 0 overwritten, 0 skipped." in out
    assert NEXT not in out


def test_an_answer_of_no_writes_nothing_says_so_and_returns_1(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.answer = False

    code = run_new_command(arguments_for(tmp_path / "simplibs-demo"))

    out = capsys.readouterr().out
    assert code == 1
    assert doubles.scaffold_calls == []
    assert out.endswith("Nothing was written. Use --yes to skip the question.\n")
    assert "Done:" not in out


def test_the_names_are_shown_even_when_the_answer_is_no(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.answer = False

    run_new_command(arguments_for(tmp_path / "simplibs-demo-lib"))

    assert "  IMPORT  demo_lib" in capsys.readouterr().out


def test_force_goes_on_to_the_writing(tmp_path: Path, doubles: Doubles) -> None:
    run_new_command(arguments_for(tmp_path / "simplibs-demo", yes=True, force=True))

    assert doubles.scaffold_calls == [((tmp_path / "simplibs-demo").resolve(), True, False)]


def test_files_that_were_skipped_are_explained_and_force_is_named(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.report = {"folders": [], "created": ["README.md"], "overwritten": [], "skipped": ["LICENSE"]}

    run_new_command(arguments_for(tmp_path / "simplibs-demo", yes=True))

    out = capsys.readouterr().out.split("\n")
    assert KEPT in out
    assert NEXT in out
    assert out.index(KEPT) < out.index(NEXT)


def test_with_force_nothing_is_skipped_so_the_hint_about_force_is_not_given(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.report = {"folders": [], "created": [], "overwritten": ["LICENSE"], "skipped": ["README.md"]}

    run_new_command(arguments_for(tmp_path / "simplibs-demo", yes=True, force=True))

    out = capsys.readouterr().out.split("\n")
    assert KEPT not in out
    assert NEXT in out


def test_when_only_overwriting_happened_the_next_step_is_still_named(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.report = {"folders": [], "created": [], "overwritten": ["LICENSE"], "skipped": []}

    run_new_command(arguments_for(tmp_path / "simplibs-demo", yes=True, force=True))

    assert NEXT in capsys.readouterr().out.split("\n")


def test_when_everything_was_skipped_there_is_nothing_to_fill_in(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.report = {"folders": [], "created": [], "overwritten": [], "skipped": ["README.md", "LICENSE"]}

    code = run_new_command(arguments_for(tmp_path / "simplibs-demo", yes=True))

    out = capsys.readouterr().out.split("\n")
    assert code == 0
    assert KEPT in out
    assert NEXT not in out


def test_a_dry_run_that_would_skip_names_the_force_but_not_the_next_step(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str]) -> None:
    doubles.report = {"folders": [], "created": ["a"], "overwritten": [], "skipped": ["b"]}

    run_new_command(arguments_for(tmp_path / "simplibs-demo", dry_run=True))

    out = capsys.readouterr().out.split("\n")
    assert KEPT in out
    assert NEXT not in out


@pytest.mark.parametrize("name", ["not-a-library", "simplibs-Bad", "simplibs-class", "simplibs-"])
def test_a_bad_name_stops_before_anything_is_shown_asked_or_written(tmp_path: Path, doubles: Doubles, capsys: pytest.CaptureFixture[str], name: str) -> None:
    with pytest.raises(GuideError):
        run_new_command(arguments_for(tmp_path / name))

    assert capsys.readouterr().out == ""
    assert doubles.questions == []
    assert doubles.scaffold_calls == []


def test_the_error_of_the_writing_is_not_caught_here(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def broken(folder: Path, *, force: bool = False, dry_run: bool = False) -> ScaffoldReport:
        raise GuideError("GUIDE_SCAFFOLD_WRITE_FAILED_ERROR", "It broke.")

    monkeypatch.setattr(command_module, "scaffold_library", broken)

    with pytest.raises(GuideError) as caught:
        run_new_command(arguments_for(tmp_path / "simplibs-demo", yes=True))

    assert caught.value.error_name == "GUIDE_SCAFFOLD_WRITE_FAILED_ERROR"


def test_a_relative_folder_is_resolved_and_a_dot_is_the_current_folder(tmp_path: Path, doubles: Doubles, monkeypatch: pytest.MonkeyPatch) -> None:
    folder = tmp_path / "simplibs-here"
    folder.mkdir()
    monkeypatch.chdir(folder)

    run_new_command(arguments_for(".", yes=True))

    assert doubles.scaffold_calls == [(folder.resolve(), False, False)]


def test_with_the_real_writing_the_files_are_made_and_a_second_run_skips_them(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    folder = tmp_path / "simplibs-demo-lib"
    answers = iter([True])
    monkeypatch.setattr(command_module, "ask_for_confirmation", lambda question: next(answers))

    first = run_new_command(arguments_for(folder))
    first_out = capsys.readouterr().out
    second = run_new_command(arguments_for(folder, yes=True))
    second_out = capsys.readouterr().out

    assert (first, second) == (0, 0)
    assert (folder / ".gitignore").is_file()
    assert NEXT in first_out
    assert KEPT in second_out
    assert NEXT not in second_out
