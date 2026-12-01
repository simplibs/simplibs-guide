import argparse
import importlib
from pathlib import Path

import pytest

from simplibs.guide.cli._helpers._runners import run_check_command
from simplibs.guide.exceptions import GuideError
from simplibs.guide.logic.check_library import Finding
from simplibs.guide.logic.check_library.constants.MANUAL_CHECKS import MANUAL_CHECKS
from simplibs.guide.logic.scaffold_library import scaffold_library


command_module = importlib.import_module("simplibs.guide.cli._helpers._runners.run_check_command")

FINDING: Finding = {"id": "todo-left:README.md", "check": "todo-left", "path": "README.md", "message": "1 x `TODO(simplibs)`, the first on line 3: 'x'"}


def arguments_for(folder: Path | str) -> argparse.Namespace:
    return argparse.Namespace(folder=str(folder))


def fake_check(monkeypatch: pytest.MonkeyPatch, findings: list[Finding]) -> list[Path]:
    called_with: list[Path] = []

    def fake(folder: Path) -> list[Finding]:
        called_with.append(folder)
        return findings

    monkeypatch.setattr(command_module, "check_library", fake)
    return called_with


def manual_lines() -> list[str]:
    return [f"  [ ] {point}" for point in MANUAL_CHECKS]


def test_nothing_found_prints_the_folder_the_sentence_and_the_points_to_check_by_hand_and_returns_0(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_check(monkeypatch, [])

    code = run_check_command(arguments_for(tmp_path))

    assert code == 0
    assert capsys.readouterr().out.split("\n") == [
        f"Checking: {tmp_path.resolve()}",
        "No problems found.",
        "",
        "To check by hand:",
        *manual_lines(),
        "",
    ]


def test_findings_are_printed_before_the_points_and_the_code_is_1(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    fake_check(monkeypatch, [FINDING])

    code = run_check_command(arguments_for(tmp_path))

    assert code == 1
    assert capsys.readouterr().out.split("\n") == [
        f"Checking: {tmp_path.resolve()}",
        "Found 1 problem:",
        "  todo-left:README.md",
        "      1 x `TODO(simplibs)`, the first on line 3: 'x'",
        "",
        "To check by hand:",
        *manual_lines(),
        "",
    ]


def test_the_points_to_check_by_hand_are_printed_whatever_the_result(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    for findings in ([], [FINDING]):
        fake_check(monkeypatch, findings)
        run_check_command(arguments_for(tmp_path))

        assert "\n".join(manual_lines()) in capsys.readouterr().out


def test_the_library_is_checked_in_the_resolved_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    called_with = fake_check(monkeypatch, [])
    (tmp_path / "simplibs-demo").mkdir()
    monkeypatch.chdir(tmp_path)

    run_check_command(arguments_for("simplibs-demo"))

    assert called_with == [(tmp_path / "simplibs-demo").resolve()]


def test_a_dot_is_the_current_folder(tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    called_with = fake_check(monkeypatch, [])
    monkeypatch.chdir(tmp_path)

    run_check_command(arguments_for("."))

    assert called_with == [tmp_path.resolve()]
    assert capsys.readouterr().out.startswith(f"Checking: {tmp_path.resolve()}\n")


def test_the_error_of_the_check_is_not_caught_here(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    def broken(folder: Path) -> list[Finding]:
        raise GuideError("GUIDE_SOME_ERROR", "It broke.")

    monkeypatch.setattr(command_module, "check_library", broken)

    with pytest.raises(GuideError):
        run_check_command(arguments_for(tmp_path))


def test_a_folder_that_does_not_exist_is_refused_by_the_real_check_after_the_folder_was_named(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    with pytest.raises(GuideError) as caught:
        run_check_command(arguments_for(tmp_path / "simplibs-nowhere"))

    assert caught.value.error_name == "GUIDE_CHECK_FOLDER_MISSING_ERROR"
    assert capsys.readouterr().out.startswith("Checking: ")


def test_a_fresh_skeleton_has_things_left_to_write_so_the_code_is_1(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = tmp_path / "simplibs-demo-lib"
    scaffold_library(folder, year=2026)
    capsys.readouterr()

    code = run_check_command(arguments_for(folder))

    out = capsys.readouterr().out
    assert code == 1
    assert "todo-left:" in out
    assert "To check by hand:" in out


def test_the_command_changes_nothing_on_the_disk(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    fake_check(monkeypatch, [FINDING])
    (tmp_path / "a.txt").write_bytes(b"a")

    run_check_command(arguments_for(tmp_path))

    assert sorted(path.name for path in tmp_path.iterdir()) == ["a.txt"]
