"""Shared fixtures — TEMPLATE. Rules and reasons: README_GUIDE_TESTS.md ("Environment and global state").

Save as tests/conftest.py. Keep only what this library needs and delete the rest.
"""
import pytest
# Outers — only if the library has process-wide state that tests may move
from simplibs.<NAME>.<path> import <GLOBAL_STATE_OBJECT>


# Every environment variable the code reads
ENVIRONMENT_NAMES = ("<VARIABLE>", "<VARIABLE>")


@pytest.fixture(autouse=True)
def restore_global_state():
    """Give every test the process-wide state as it found it.

    A test moves the state freely (it changes the attribute, never rebinds the name);
    whatever it does, the next test starts from the original position.
    """

    saved = <GLOBAL_STATE_OBJECT>.<attribute>
    yield
    <GLOBAL_STATE_OBJECT>.<attribute> = saved


@pytest.fixture
def clean_environment(monkeypatch):
    """Remove every environment variable that influences the code.

    Opt-in: a test that reads the environment asks for this fixture and then sets
    only what it needs; `monkeypatch` puts the real environment back afterwards.
    """

    for name in ENVIRONMENT_NAMES:
        monkeypatch.delenv(name, raising=False)
