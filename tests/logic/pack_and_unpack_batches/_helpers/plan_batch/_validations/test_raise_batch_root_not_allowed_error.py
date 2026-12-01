from collections.abc import Callable

from simplibs.guide.logic.pack_and_unpack_batches._helpers.plan_batch._validations import raise_batch_root_not_allowed_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_root_not_allowed_error("docs/a.md", ("src", "tests")),
        error_name="GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR",
        what="A path of the batch does not start in an allowed folder.",
        value="docs/a.md",
        expected="a path that starts with one of ('src', 'tests')",
        how_to_fix=(
            "Correct the path in the batch; no file has been written.",
            "Or leave `allowed_roots` (the option `--only` of the command) out to allow any first folder.",
        ),
    )


def test_the_allowed_folders_come_from_the_caller(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: raise_batch_root_not_allowed_error("a.py", ("src",)),
        error_name="GUIDE_BATCH_ROOT_NOT_ALLOWED_ERROR",
        what="A path of the batch does not start in an allowed folder.",
        value="a.py",
        expected="a path that starts with one of ('src',)",
        how_to_fix=(
            "Correct the path in the batch; no file has been written.",
            "Or leave `allowed_roots` (the option `--only` of the command) out to allow any first folder.",
        ),
    )
