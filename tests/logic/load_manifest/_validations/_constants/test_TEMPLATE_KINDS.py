from simplibs.guide.logic.load_manifest._validations._constants import TEMPLATE_KINDS


def test_there_are_exactly_four_kinds() -> None:
    assert TEMPLATE_KINDS == {"copy", "tokens", "fill", "empty"}


def test_the_kinds_cannot_be_changed() -> None:
    assert type(TEMPLATE_KINDS) is frozenset
