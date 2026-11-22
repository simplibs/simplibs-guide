import importlib
import runpy
import sys
from pathlib import Path

import pytest


MODULE = "simplibs.guide.__main__"


def test_run_as_a_module_it_ends_with_the_exit_code_of_the_command(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.delitem(sys.modules, MODULE, raising=False)
    monkeypatch.setattr(sys, "argv", ["simplibs-guide", "--help"])

    with pytest.raises(SystemExit) as caught:
        runpy.run_module(MODULE, run_name="__main__")

    assert caught.value.code == 0
    assert "simplibs-guide" in capsys.readouterr().out


def test_run_as_a_module_a_failure_of_the_command_is_the_exit_code_1(monkeypatch: pytest.MonkeyPatch, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.delitem(sys.modules, MODULE, raising=False)
    monkeypatch.setattr(sys, "argv", ["simplibs-guide", "check", str(tmp_path / "simplibs-nowhere")])

    with pytest.raises(SystemExit) as caught:
        runpy.run_module(MODULE, run_name="__main__")

    assert caught.value.code == 1
    assert capsys.readouterr().err.startswith("GUIDE_CHECK_FOLDER_MISSING_ERROR: ")


def test_run_as_a_module_a_wrong_usage_is_the_exit_code_2(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    monkeypatch.delitem(sys.modules, MODULE, raising=False)
    monkeypatch.setattr(sys, "argv", ["simplibs-guide"])

    with pytest.raises(SystemExit) as caught:
        runpy.run_module(MODULE, run_name="__main__")

    assert caught.value.code == 2
    assert "usage:" in capsys.readouterr().err


def test_importing_the_module_does_not_start_the_command(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delitem(sys.modules, MODULE, raising=False)
    monkeypatch.setattr(sys, "argv", ["simplibs-guide", "--help"])

    module = importlib.import_module(MODULE)

    assert callable(module.run_cli)
    sys.modules.pop(MODULE, None)
