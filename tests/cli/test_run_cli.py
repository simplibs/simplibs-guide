import argparse
import importlib
import sys
from pathlib import Path

import pytest

from simplibs.guide.cli import run_cli
from simplibs.guide.exceptions import GuideError


run_cli_module = importlib.import_module("simplibs.guide.cli.run_cli")
parser_module = importlib.import_module("simplibs.guide.cli._helpers.build_parser")


def handlers_returning(monkeypatch: pytest.MonkeyPatch, result: int) -> list[argparse.Namespace]:
    received: list[argparse.Namespace] = []

    def handler(arguments: argparse.Namespace) -> int:
        received.append(arguments)
        return result

    monkeypatch.setattr(parser_module, "run_new_command", handler)
    monkeypatch.setattr(parser_module, "run_check_command", handler)
    return received


def handlers_raising(monkeypatch: pytest.MonkeyPatch, error: BaseException) -> None:
    def handler(arguments: argparse.Namespace) -> int:
        raise error

    monkeypatch.setattr(parser_module, "run_new_command", handler)
    monkeypatch.setattr(parser_module, "run_check_command", handler)


@pytest.mark.parametrize("code", [0, 1, 2, 7])
def test_the_code_of_the_handler_is_the_exit_code(monkeypatch: pytest.MonkeyPatch, code: int) -> None:
    handlers_returning(monkeypatch, code)

    assert run_cli(["check"]) == code


@pytest.mark.parametrize("command", ["new", "check"])
def test_the_handler_of_the_command_gets_the_parsed_arguments(monkeypatch: pytest.MonkeyPatch, command: str) -> None:
    received = handlers_returning(monkeypatch, 0)

    run_cli([command, "simplibs-demo"])

    assert [(arguments.command, arguments.folder) for arguments in received] == [(command, "simplibs-demo")]


def test_without_arguments_the_command_line_of_the_program_is_read(monkeypatch: pytest.MonkeyPatch) -> None:
    received = handlers_returning(monkeypatch, 0)
    monkeypatch.setattr(sys, "argv", ["simplibs-guide", "check", "simplibs-from-argv"])

    assert run_cli() == 0
    assert [arguments.folder for arguments in received] == ["simplibs-from-argv"]


def test_an_empty_list_of_arguments_is_not_the_command_line_of_the_program(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.setattr(sys, "argv", ["simplibs-guide", "check"])

    assert run_cli([]) == 2
    assert capsys.readouterr().err != ""


def test_help_is_an_exit_code_0_and_is_written_to_the_output(capsys: pytest.CaptureFixture[str]) -> None:
    assert run_cli(["--help"]) == 0

    captured = capsys.readouterr()
    assert "simplibs-guide" in captured.out
    assert captured.err == ""


@pytest.mark.parametrize("arguments", [[], ["unknown"], ["new", "a", "b"], ["check", "--force"], ["--version"]])
def test_a_wrong_usage_is_an_exit_code_2_and_a_message_on_the_error_output(arguments: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    assert run_cli(arguments) == 2

    captured = capsys.readouterr()
    assert captured.out == ""
    assert "usage:" in captured.err


class FakeParser:
    def __init__(self, signal: BaseException) -> None:
        self.signal = signal

    def parse_args(self, argv: object) -> argparse.Namespace:
        raise self.signal


@pytest.mark.parametrize(
    ("signal", "code"),
    [
        pytest.param(SystemExit(0), 0, id="a-number-0"),
        pytest.param(SystemExit(2), 2, id="a-number-2"),
        pytest.param(SystemExit(5), 5, id="any-number"),
        pytest.param(SystemExit("a message"), 1, id="a-message-is-a-failure"),
        pytest.param(SystemExit(), 1, id="no-code-is-a-failure"),
        pytest.param(SystemExit(None), 1, id="none-is-a-failure"),
    ],
)
def test_the_exit_of_the_parser_becomes_the_exit_code_and_what_is_no_number_is_a_failure(
    monkeypatch: pytest.MonkeyPatch, signal: SystemExit, code: int
) -> None:
    monkeypatch.setattr(run_cli_module, "build_parser", lambda: FakeParser(signal))

    assert run_cli(["anything"]) == code


def test_an_error_of_the_library_is_printed_as_its_card_on_the_error_output_and_the_code_is_1(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    handlers_raising(
        monkeypatch,
        GuideError("GUIDE_SOME_ERROR", "It broke.", value="x", expected="y", how_to_fix=("Try again.",)),
    )

    assert run_cli(["check"]) == 1

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == (
        "GUIDE_SOME_ERROR: It broke.\n"
        "  value:      'x'\n"
        "  expected:   y\n"
        "  how to fix:\n"
        "    - Try again.\n"
    )


def test_ctrl_c_is_cancelled_with_the_code_130(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    handlers_raising(monkeypatch, KeyboardInterrupt())

    assert run_cli(["check"]) == 130

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "Cancelled.\n"


def test_a_pipe_closed_by_the_reader_is_the_code_1_and_the_output_is_silenced(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    handlers_raising(monkeypatch, BrokenPipeError())
    silenced: list[bool] = []
    monkeypatch.setattr(run_cli_module, "silence_closed_stdout", lambda: silenced.append(True))

    assert run_cli(["check"]) == 1

    captured = capsys.readouterr()
    assert (captured.out, captured.err) == ("", "")
    assert silenced == [True]


def test_a_closed_pipe_is_survived_when_the_output_cannot_be_redirected(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    # The captured output has no file number, so the real silencing finds nothing to redirect and the output of the test run stays what it is.
    handlers_raising(monkeypatch, BrokenPipeError())

    assert run_cli(["check"]) == 1
    assert capsys.readouterr().err == ""


def test_any_other_error_is_not_hidden(monkeypatch: pytest.MonkeyPatch) -> None:
    handlers_raising(monkeypatch, RuntimeError("a bug"))

    with pytest.raises(RuntimeError):
        run_cli(["check"])


def test_the_arguments_are_keyword_free_and_may_be_a_tuple(monkeypatch: pytest.MonkeyPatch) -> None:
    received = handlers_returning(monkeypatch, 0)

    assert run_cli(("check", "simplibs-demo")) == 0
    assert received[0].folder == "simplibs-demo"


def test_with_the_real_commands_a_library_is_made_and_then_checked(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = tmp_path / "simplibs-demo-lib"

    made = run_cli(["new", str(folder), "--yes"])
    capsys.readouterr()
    checked = run_cli(["check", str(folder)])

    assert made == 0
    assert (folder / "pyproject.toml").is_file()
    assert checked == 1
    assert "Found" in capsys.readouterr().out


def test_with_the_real_check_a_folder_that_does_not_exist_is_a_card_and_the_code_1(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    assert run_cli(["check", str(tmp_path / "simplibs-nowhere")]) == 1

    assert capsys.readouterr().err.startswith("GUIDE_CHECK_FOLDER_MISSING_ERROR: ")


def test_with_the_real_new_a_bad_name_is_a_card_the_code_1_and_nothing_is_made(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    folder = tmp_path / "not-a-library"

    assert run_cli(["new", str(folder), "--yes"]) == 1

    assert capsys.readouterr().err.startswith("GUIDE_NAMES_MISSING_PREFIX_ERROR: ")
    assert not folder.exists()
