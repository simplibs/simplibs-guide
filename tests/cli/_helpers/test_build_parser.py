import argparse

import pytest

from simplibs.guide.cli._helpers import build_parser
from simplibs.guide.cli._helpers._runners import (
    run_check_command,
    run_create_bare_batch_command,
    run_create_batch_command,
    run_create_files_command,
    run_new_command,
    run_zip_command,
)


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
    assert callable(parse("create-files", "b.txt").handler)
    assert callable(parse("zip").handler)


def test_the_command_create_files_with_a_batch_only_has_its_defaults() -> None:
    assert vars(parse("create-files", "b.txt")) == {
        "command": "create-files",
        "batch": "b.txt",
        "folder": ".",
        "only": None,
        "dry_run": False,
        "handler": run_create_files_command,
    }


def test_the_command_create_files_takes_a_batch() -> None:
    assert parse("create-files", "my_batch.txt").batch == "my_batch.txt"


@pytest.mark.parametrize("arguments", [(), ("--dry-run",), ("-C", "lib"), ("--only", "src")], ids=["nothing", "dry-run", "folder", "only"])
def test_the_command_create_files_without_a_batch_is_refused(arguments: tuple[str, ...], capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as caught:
        parse("create-files", *arguments)

    assert caught.value.code == 2
    assert "required: batch" in capsys.readouterr().err


@pytest.mark.parametrize("switch", ["-C", "--folder"])
def test_the_folder_of_create_files_has_a_short_and_a_long_form(switch: str) -> None:
    assert parse("create-files", switch, "lib", "b.txt").folder == "lib"


def test_the_option_only_may_be_repeated_and_the_folders_come_in_the_order_given() -> None:
    assert parse("create-files", "--only", "src", "--only", "tests", "b.txt").only == ["src", "tests"]


def test_the_dry_run_of_create_files_is_a_switch() -> None:
    assert parse("create-files", "--dry-run", "b.txt").dry_run is True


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


def test_the_command_zip_with_nothing_else_has_its_defaults() -> None:
    assert vars(parse("zip")) == {
        "command": "zip",
        "folder": ".",
        "output": None,
        "dry_run": False,
        "handler": run_zip_command,
    }


def test_the_command_zip_takes_a_folder() -> None:
    assert parse("zip", "lib").folder == "lib"


@pytest.mark.parametrize("switch", ["-o", "--output"])
def test_the_zip_to_write_has_a_short_and_a_long_form(switch: str) -> None:
    assert parse("zip", switch, "out.zip").output == "out.zip"


def test_the_dry_run_of_zip_is_a_switch() -> None:
    assert parse("zip", "--dry-run").dry_run is True


def test_the_options_of_zip_may_stand_before_the_folder() -> None:
    arguments = parse("zip", "--dry-run", "-o", "out.zip", "lib")

    assert (arguments.folder, arguments.output, arguments.dry_run) == ("lib", "out.zip", True)


def test_the_help_of_zip_names_its_options(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["zip", "--help"])

    out = capsys.readouterr().out
    assert "folder" in out
    assert "--output" in out
    assert "--dry-run" in out


def test_the_help_of_the_program_names_zip(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["--help"])

    assert "zip" in capsys.readouterr().out


# ---------------------------------------------------------------- create-batch and create-bare-batch

BATCH_COMMANDS = [
    pytest.param("create-batch", run_create_batch_command, id="create-batch"),
    pytest.param("create-bare-batch", run_create_bare_batch_command, id="create-bare-batch"),
]


@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_a_batch_command_with_nothing_else_has_its_defaults(command: str, handler: object) -> None:
    assert vars(parse(command)) == {
        "command": command,
        "folder": ".",
        "output": None,
        "max_depth": None,
        "dry_run": False,
        "handler": handler,
    }


@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_the_handler_of_a_batch_command_can_be_called(command: str, handler: object) -> None:
    assert callable(parse(command).handler)
    assert parse(command).handler is handler


@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_a_batch_command_takes_a_folder(command: str, handler: object) -> None:
    assert parse(command, "my/lib").folder == "my/lib"


@pytest.mark.parametrize("switch", ["-o", "--output"])
@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_the_output_of_a_batch_command_has_a_short_and_a_long_form(command: str, handler: object, switch: str) -> None:
    assert parse(command, switch, "out.txt").output == "out.txt"


@pytest.mark.parametrize(("depth", "number"), [("0", 0), ("3", 3), ("-1", -1)])
@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_the_depth_of_a_batch_command_is_a_whole_number_and_the_library_judges_it(
    command: str, handler: object, depth: str, number: int
) -> None:
    assert parse(command, "--max-depth", depth).max_depth == number


@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_the_dry_run_of_a_batch_command_is_a_switch(command: str, handler: object) -> None:
    assert parse(command, "--dry-run").dry_run is True
    assert parse(command).dry_run is False


@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_the_switches_of_a_batch_command_may_stand_before_the_folder(command: str, handler: object) -> None:
    arguments = parse(command, "--dry-run", "--max-depth", "2", "-o", "out.txt", "my/lib")

    assert (arguments.folder, arguments.output, arguments.max_depth, arguments.dry_run) == ("my/lib", "out.txt", 2, True)


@pytest.mark.parametrize(
    "arguments",
    [
        pytest.param(["a", "b"], id="two-folders"),
        pytest.param(["--max-depth"], id="a-depth-without-a-number"),
        pytest.param(["--max-depth", "abc"], id="a-depth-that-is-a-word"),
        pytest.param(["--max-depth", "1.5"], id="a-depth-that-is-no-whole-number"),
        pytest.param(["--output"], id="an-output-without-a-name"),
        pytest.param(["--bogus"], id="an-unknown-switch"),
    ],
)
@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_a_wrong_usage_of_a_batch_command_ends_in_the_exit_code_2(
    command: str, handler: object, arguments: list[str], capsys: pytest.CaptureFixture[str]
) -> None:
    with pytest.raises(SystemExit) as caught:
        parse(command, *arguments)

    assert caught.value.code == 2
    assert "usage:" in capsys.readouterr().err


@pytest.mark.parametrize(("command", "handler"), BATCH_COMMANDS)
def test_the_help_of_a_batch_command_ends_in_the_exit_code_0_and_names_its_options(
    command: str, handler: object, capsys: pytest.CaptureFixture[str]
) -> None:
    with pytest.raises(SystemExit) as caught:
        parse(command, "--help")

    out = capsys.readouterr().out
    assert caught.value.code == 0
    assert "--output" in out
    assert "--max-depth" in out
    assert "--dry-run" in out


def test_the_help_of_the_program_names_both_batch_commands(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit):
        build_parser().parse_args(["--help"])

    out = capsys.readouterr().out
    assert "create-batch" in out
    assert "create-bare-batch" in out
