import pytest

from simplibs.guide.cli._helpers._runners._tools import ask_for_confirmation


def answer_with(monkeypatch: pytest.MonkeyPatch, text: str) -> list[str]:
    prompts: list[str] = []

    def fake_input(prompt: str = "") -> str:
        prompts.append(prompt)
        return text

    monkeypatch.setattr("builtins.input", fake_input)
    return prompts


@pytest.mark.parametrize("text", ["y", "Y", "yes", "YES", "Yes", "yEs", " y", "y ", "  yes  ", "\ty\t", "y\n"])
def test_a_clear_yes_in_any_case_with_any_spaces_is_a_yes(monkeypatch: pytest.MonkeyPatch, text: str) -> None:
    answer_with(monkeypatch, text)

    assert ask_for_confirmation("Go on?") is True


@pytest.mark.parametrize("text", ["", " ", "n", "N", "no", "NO", "yeah", "ye", "yy", "yes please", "1", "true", "ok", "ano", "y es"])
def test_everything_else_is_a_no(monkeypatch: pytest.MonkeyPatch, text: str) -> None:
    answer_with(monkeypatch, text)

    assert ask_for_confirmation("Go on?") is False


def test_the_question_is_asked_once_with_the_choices_and_the_default_added(monkeypatch: pytest.MonkeyPatch) -> None:
    prompts = answer_with(monkeypatch, "y")

    ask_for_confirmation("Make the files here?")

    assert prompts == ["Make the files here? [y/N] "]


def test_a_closed_input_cannot_answer_and_counts_as_a_no(monkeypatch: pytest.MonkeyPatch) -> None:
    def closed(prompt: str = "") -> str:
        raise EOFError

    monkeypatch.setattr("builtins.input", closed)

    assert ask_for_confirmation("Go on?") is False


def test_ctrl_c_is_not_caught_here_so_the_command_line_can_end_with_its_own_code(monkeypatch: pytest.MonkeyPatch) -> None:
    def interrupted(prompt: str = "") -> str:
        raise KeyboardInterrupt

    monkeypatch.setattr("builtins.input", interrupted)

    with pytest.raises(KeyboardInterrupt):
        ask_for_confirmation("Go on?")


def test_nothing_is_printed_besides_the_prompt_of_input(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    answer_with(monkeypatch, "y")

    ask_for_confirmation("Go on?")

    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == ""
