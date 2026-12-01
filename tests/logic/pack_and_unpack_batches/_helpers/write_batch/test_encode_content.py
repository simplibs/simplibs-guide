import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.write_batch import encode_content

# A content, and the bytes of the file it makes.
CASES = [
    pytest.param("", b"", id="empty-stays-empty"),
    pytest.param("a", b"a\n", id="one-newline-is-added"),
    pytest.param("a\nb", b"a\nb\n", id="the-inner-lines-stay"),
    pytest.param("a\r\nb", b"a\r\nb\n", id="a-line-end-of-windows-inside-stays"),
    pytest.param("\n", b"\n\n", id="a-newline-is-a-content"),
    pytest.param("příliš", "příliš\n".encode("utf-8"), id="utf-8"),
    pytest.param("  indented", b"  indented\n", id="spaces-stay"),
]


@pytest.mark.parametrize(("content", "expected"), CASES)
def test_the_bytes_of_a_content(content: str, expected: bytes) -> None:
    assert encode_content(content) == expected


def test_the_result_is_bytes() -> None:
    assert type(encode_content("a")) is bytes
    assert type(encode_content("")) is bytes
