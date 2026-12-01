from collections.abc import Callable

from simplibs.guide.logic.scaffold_library._validations._raise_target_conflict_error import _raise_target_conflict_error


def test_the_card_of_the_error(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_target_conflict_error("/work/simplibs-x/docs", "it is a file, but a folder is needed"),
        error_name="GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR",
        what="A path of the new library clashes with something on the disk: it is a file, but a folder is needed.",
        value="/work/simplibs-x/docs",
        expected="a path that is free, or already of the kind the library needs",
        how_to_fix=(
            "Move or rename what stands there; no file of the library has been written.",
            "Or make the library in another folder.",
        ),
    )


def test_the_path_and_the_problem_come_from_the_caller(assert_card: Callable[..., None]) -> None:
    assert_card(
        lambda: _raise_target_conflict_error("a/b.txt", "it is a folder, but a file is needed"),
        error_name="GUIDE_SCAFFOLD_TARGET_CONFLICT_ERROR",
        what="A path of the new library clashes with something on the disk: it is a folder, but a file is needed.",
        value="a/b.txt",
        expected="a path that is free, or already of the kind the library needs",
        how_to_fix=(
            "Move or rename what stands there; no file of the library has been written.",
            "Or make the library in another folder.",
        ),
    )
