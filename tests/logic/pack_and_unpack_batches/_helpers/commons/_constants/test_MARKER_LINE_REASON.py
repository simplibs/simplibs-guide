from simplibs.guide.logic.pack_and_unpack_batches._helpers.commons._constants import MARKER_LINE_REASON


def test_the_reason_why_a_file_with_a_marker_line_is_left_out() -> None:
    assert MARKER_LINE_REASON == "has a line that starts with `# >>> `"


def test_the_reason_shows_the_marker_with_the_space_after_it() -> None:
    # The space matters: it is what makes a line a marker.
    assert "`# >>> `" in MARKER_LINE_REASON
