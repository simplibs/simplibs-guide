import os
import sys
import types
from pathlib import Path

import pytest

from simplibs.guide.cli._helpers import silence_closed_stdout


def test_what_is_written_to_the_output_afterwards_goes_nowhere(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    target = tmp_path / "out.txt"
    descriptor = os.open(target, os.O_RDWR | os.O_CREAT)
    monkeypatch.setattr(sys, "stdout", types.SimpleNamespace(fileno=lambda: descriptor))
    try:
        silence_closed_stdout()
        os.write(descriptor, b"lost")
    finally:
        os.close(descriptor)

    assert target.read_bytes() == b""


def test_an_output_without_a_file_number_is_left_alone(capsys: pytest.CaptureFixture[str]) -> None:
    assert silence_closed_stdout() is None

    print("still written")
    assert capsys.readouterr().out == "still written\n"


def test_a_file_number_that_cannot_be_used_is_no_second_error(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr(sys, "stdout", types.SimpleNamespace(fileno=lambda: 1_000_000))

    assert silence_closed_stdout() is None


def test_the_null_device_is_not_left_open(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    descriptor = os.open(tmp_path / "out.txt", os.O_RDWR | os.O_CREAT)
    monkeypatch.setattr(sys, "stdout", types.SimpleNamespace(fileno=lambda: descriptor))
    try:
        silence_closed_stdout()
        probe = os.open(os.devnull, os.O_WRONLY)
        os.close(probe)
        next_descriptor = os.open(os.devnull, os.O_WRONLY)
        os.close(next_descriptor)
    finally:
        os.close(descriptor)

    assert next_descriptor == probe
