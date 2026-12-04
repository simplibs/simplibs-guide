from simplibs.guide.logic.check_library.constants.MANUAL_CHECKS import MANUAL_CHECKS


def test_the_points_are_a_tuple_of_texts() -> None:
    assert type(MANUAL_CHECKS) is tuple
    assert all(type(point) is str for point in MANUAL_CHECKS)


def test_there_are_six_points_that_no_tool_can_answer() -> None:
    assert len(MANUAL_CHECKS) == 6


def test_every_point_is_one_sentence_on_one_line() -> None:
    for point in MANUAL_CHECKS:
        assert point == point.strip()
        assert point.endswith(".")
        assert "\n" not in point


def test_no_point_is_listed_twice() -> None:
    assert len(set(MANUAL_CHECKS)) == len(MANUAL_CHECKS)


def test_the_points_the_checklist_keeps_for_a_person_are_there() -> None:
    joined = "\n".join(MANUAL_CHECKS)

    assert "CHANGELOG" in joined
    assert "py.typed" in joined
    assert "secret" in joined
    assert "CI is green" in joined


def test_the_point_about_the_changelog_tells_a_first_release_from_a_later_one() -> None:
    assert "a first release also has the five fixed sections" in MANUAL_CHECKS[0]
