from collections.abc import Callable

from simplibs.guide.logic.pack_and_unpack_batches._helpers.plan_batch._validations import raise_batch_empty_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        raise_batch_empty_error,
        error_name="GUIDE_BATCH_EMPTY_ERROR",
        what="The batch has no marker line, so it holds no file.",
        value=None,
        expected="at least one line `# >>> relative/path`",
        how_to_fix=(
            "Start every file of the batch with a line `# >>> relative/path` and put its content under it.",
            "Check that the right file was given and that it is not empty.",
        ),
    )
