import argparse

import pytest

from simplibs.guide.cli._helpers import build_parser, run_check_command, run_create_files_command, run_new_command


def parse(*arguments: str) -> argparse.Namespace:
    return build_parser().parse_args(list(arguments))


def test_the_parser_is_the_parser_of_simplibs_guide() -> None:
    parser = build_parser()

    assert isinstance(parser, argparse.ArgumentParser)
    assert parser.prog == "simplibs-guide"


def test_every_call_gives_a_new_parser() -> None:
    assert build_parser() is not build_parser()


def test_the_command_new_with_nothing_else_has_its_defaults() -> None:
    arguments = parse("new")

    assert vars(arguments) == {
        "command": "new",
        "folder": ".",
        "yes": False,
        "dry_run": False,
        "force": False,
        "handler": run_new_command,
    }


def test_the_command_new_takes_a_folder_and_its_three_switches() -> None:
    arguments = parse("new", "simplibs-demo", "--yes", "--dry-run", "--force")

    assert (arguments.folder, arguments.yes, arguments.dry_run, arguments.force) == ("simplibs-demo", True, True, True)


def test_yes_has_a_short_form() -> None:
    assert parse("new", "-y").yes is True


@pytest.mark.parametrize("switch", ["--yes", "--dry-run", "--force"])
def test_each_switch_of_new_works_alone(switch: str) -> None:
    arguments = vars(parse("new", switch))

    assert [name for name in ("yes", "dry_run", "force") if arguments[name]] == [switch.lstrip("-").replace("-", "_")]


def test_the_command_check_with_nothing_else_has_its_defaults() -> None:
    assert vars(parse("check")) == {"command": "check", "folder": ".", "handler": run_check_command}


def test_the_command_check_takes_a_folder() -> None:
    assert parse("check", "simplibs-demo").folder == "simplibs-demo"


def test_the_switches_may_stand_before_the_folder() -> None:
    arguments = parse("new", "--force", "simplibs-demo")

    assert (arguments.folder, arguments.force) == ("simplibs-demo", True)


@pytest.mark.parametrize(
    "arguments",
    [
        pytest.param([], id="no-command"),
        pytest.param(["unknown"], id="an-unknown-command"),
        pytest.param(["new", "a", "b"], id="two-folders"),
        pytest.param(["new", "--unknown"], id="an-unknown-switch-of-new"),
        pytest.param(["check", "--force"], id="a-switch-that-belongs-to-new"),
        pytest.param(["check", "a", "b"], id="two-folders-for-check"),
        pytest.param(["create-files", "a", "b"], id="two-batches"),
        pytest.param(["create-files", "--force"], id="a-switch-that-create-files-does-not-know"),
        pytest.param(["create-files", "-C"], id="a-folder-option-without-a-folder"),
        pytest.param(["create-files", "--only"], id="an-only-option-without-a-folder"),
        pytest.param(["--force"], id="a-switch-without-a-command"),
    ],
)
def test_a_wrong_usage_ends_in_the_exit_code_2(arguments: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as caught:
        build_parser().parse_args(arguments)

    assert caught.value.code == 2
    assert capsys.readouterr().err != ""


@pytest.mark.parametrize("arguments", [["--help"], ["-h"], ["new", "--help"], ["check", "-h"], ["create-files", "-h"]])
def test_help_ends_in_the_exit_code_0_and_writes_to_the_output(arguments: list[str], capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as caught:
        build_parser().parse_args(arguments)

    assert caught.value.code == 0
    assert "simplibs-guide" in capsys.readouterr().out


def test_the_help_of_the_program_names_both_commands(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["--help"])

    out = capsys.readouterr().out
    assert "new" in out
    assert "check" in out


def test_every_command_sets_a_handler_that_can_be_called() -> None:
    assert callable(parse("new").handler)
    assert callable(parse("check").handler)
    assert callable(parse("create-files").handler)


def test_the_command_create_files_with_nothing_else_has_its_defaults() -> None:
    assert vars(parse("create-files")) == {
        "command": "create-files",
        "batch": None,
        "folder": ".",
        "only": None,
        "dry_run": False,
        "handler": run_create_files_command,
    }


def test_the_command_create_files_takes_a_batch() -> None:
    assert parse("create-files", "my_batch.txt").batch == "my_batch.txt"


@pytest.mark.parametrize("switch", ["-C", "--folder"])
def test_the_folder_of_create_files_has_a_short_and_a_long_form(switch: str) -> None:
    assert parse("create-files", switch, "lib").folder == "lib"


def test_the_option_only_may_be_repeated_and_the_folders_come_in_the_order_given() -> None:
    assert parse("create-files", "--only", "src", "--only", "tests").only == ["src", "tests"]


def test_the_dry_run_of_create_files_is_a_switch() -> None:
    assert parse("create-files", "--dry-run").dry_run is True


def test_the_options_of_create_files_may_stand_before_the_batch() -> None:
    arguments = parse("create-files", "--dry-run", "-C", "lib", "--only", "src", "my_batch.txt")

    assert (arguments.batch, arguments.folder, arguments.only, arguments.dry_run) == ("my_batch.txt", "lib", ["src"], True)


def test_the_help_of_create_files_names_its_options(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["create-files", "--help"])

    out = capsys.readouterr().out
    assert "batch" in out
    assert "--folder" in out
    assert "--only" in out
    assert "--dry-run" in out


def test_the_help_of_the_program_names_create_files(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["--help"])

    assert "create-files" in capsys.readouterr().out
