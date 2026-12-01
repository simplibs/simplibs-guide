import ast

import pytest

from simplibs.guide.logic.pack_and_unpack_batches._helpers.create_bare_batch import strip_python_source

# One table: the source, and the code that is left (without a line end at the end, as the function gives it).
CASES = [
    # ---- comments
    pytest.param(
        "#!/usr/bin/env python\n# -*- coding: utf-8 -*-\n# type: ignore\nx = 1\n",
        "x = 1",
        id="the-shebang-the-coding-line-and-the-type-comment-go",
    ),
    pytest.param(
        "x = 1\n# top\ndef f():\n    # inside\n    return 1\n    # after the body\n",
        "x = 1\n\ndef f():\n    return 1",
        id="a-comment-goes-at-any-indentation",
    ),
    pytest.param(
        "if x:\n\t# a\n\tpass\n",
        "if x:\n\tpass",
        id="a-comment-indented-with-a-tab-goes",
    ),
    pytest.param(
        "x = [\n    # one\n    1,\n    # two\n    2,\n]\n",
        "x = [\n    1,\n    2,\n]",
        id="a-comment-inside-an-open-bracket-goes",
    ),
    pytest.param(
        "x = 1  # keep me\ny = 2 # keep me too\n",
        "x = 1  # keep me\ny = 2 # keep me too",
        id="a-comment-after-code-stays",
    ),
    pytest.param(
        "x = 1\n# the end",
        "x = 1",
        id="a-comment-at-the-end-without-a-line-end-goes",
    ),
    pytest.param(
        "# only\n# comments\n",
        "",
        id="a-module-of-only-comments-is-empty",
    ),
    # ---- docstrings
    pytest.param(
        'def f():\n    """Doc."""\n    return 1\n',
        "def f():\n    return 1",
        id="a-docstring-in-double-quotes-goes",
    ),
    pytest.param(
        "def f():\n    '''Doc.'''\n    return 1\n",
        "def f():\n    return 1",
        id="a-docstring-in-single-quotes-goes",
    ),
    pytest.param(
        "def f():\n    'Doc.'\n    return 1\n",
        "def f():\n    return 1",
        id="a-docstring-in-one-single-quote-goes",
    ),
    pytest.param(
        'def f():\n    """One.\n\n    Two.\n    """\n    return 1\n',
        "def f():\n    return 1",
        id="a-docstring-over-several-lines-goes",
    ),
    pytest.param(
        'class A:\n    """Doc."""\n    x = 1\n',
        "class A:\n    x = 1",
        id="the-docstring-of-a-class-with-a-body-goes",
    ),
    pytest.param(
        'class A:\n    """Doc."""\n',
        "class A:\n    ...",
        id="a-class-with-only-a-docstring-gets-the-dots-with-its-indentation",
    ),
    pytest.param(
        'class A:\n\t"""Doc."""\n',
        "class A:\n\t...",
        id="the-dots-keep-a-tab-indentation",
    ),
    pytest.param(
        'def f():\n    """One.\n\n    Two.\n    """\n',
        "def f():\n    ...",
        id="a-function-with-only-a-docstring-over-several-lines-gets-the-dots",
    ),
    pytest.param(
        'def f(): """Doc."""\n',
        "def f(): ...",
        id="a-docstring-on-the-line-of-the-def-is-replaced-by-the-dots",
    ),
    pytest.param(
        'async def f():\n    """Doc."""\n',
        "async def f():\n    ...",
        id="an-async-function-with-only-a-docstring",
    ),
    pytest.param(
        'def f():\n    def g():\n        """Doc."""\n    return g\n',
        "def f():\n    def g():\n        ...\n    return g",
        id="a-nested-function-with-only-a-docstring",
    ),
    pytest.param(
        'class A:\n    class B:\n        """Doc."""\n    x = 1\n',
        "class A:\n    class B:\n        ...\n    x = 1",
        id="a-nested-class-with-only-a-docstring",
    ),
    pytest.param(
        'def f():\n    """Doc."""  # trailing\n    return 1\n',
        "def f():\n    return 1",
        id="the-trailing-comment-goes-with-a-docstring-that-is-dropped",
    ),
    pytest.param(
        'class A:\n    """Doc."""  # trailing\n',
        "class A:\n    ...  # trailing",
        id="a-comment-after-a-docstring-that-is-replaced-by-the-dots-stays",
    ),
    pytest.param(
        'def f():\n    """Doc."""; return 1\n',
        "def f():\n    ...; return 1",
        id="code-after-the-docstring-on-its-line-stays-and-the-dots-take-its-place",
    ),
    pytest.param(
        'def f():\n    """Doc."""; return 1  # keep\n',
        "def f():\n    ...; return 1  # keep",
        id="code-and-a-comment-after-the-docstring-stay",
    ),
    pytest.param(
        'def f(): """Doc."""; return 1\n',
        "def f(): ...; return 1",
        id="code-after-a-docstring-on-the-line-of-the-def",
    ),
    pytest.param(
        '"""Doc."""; x = 1\n',
        "...; x = 1",
        id="code-after-the-docstring-of-a-module-stays",
    ),
    pytest.param(
        '"""Module doc."""\n',
        "",
        id="a-module-with-only-a-docstring-is-empty",
    ),
    pytest.param(
        '"""Doc."""\nimport os\nx = os.sep\n',
        "import os\n\nx = os.sep",
        id="the-docstring-of-a-module-goes",
    ),
    pytest.param(
        "'Doc.'\nx = 1\n",
        "x = 1",
        id="the-docstring-of-a-module-in-single-quotes-goes",
    ),
    pytest.param(
        'def f():\n    x = 1\n    """Not a docstring."""\n    return x\n',
        'def f():\n    x = 1\n    """Not a docstring."""\n    return x',
        id="a-string-that-is-not-the-first-statement-stays",
    ),
    pytest.param(
        'b"""Bytes."""\nx = 1\n',
        'b"""Bytes."""\nx = 1',
        id="a-bytes-literal-is-no-docstring",
    ),
    pytest.param(
        'f"Not {1} a docstring"\nx = 1\n',
        'f"Not {1} a docstring"\nx = 1',
        id="an-f-string-is-no-docstring",
    ),
    # ---- the design notes
    pytest.param(
        'x = 1\n_DESIGN_NOTES = """\n# Title\n\nbody\n"""\n',
        "x = 1",
        id="the-design-notes-as-an-assignment-go-whole",
    ),
    pytest.param(
        'from typing import Final\n_DESIGN_NOTES: Final[str] = """\n# Title\n"""\nx = 1\n',
        "from typing import Final\n\nx = 1",
        id="the-design-notes-as-an-annotated-assignment-go-whole",
    ),
    pytest.param(
        '_DESIGN_NOTES = """\nx\n"""\n\n\ndef f():\n    pass\n',
        "def f():\n    pass",
        id="a-function-after-the-design-notes-is-the-first-thing-left",
    ),
    pytest.param(
        'def f():\n    _DESIGN_NOTES = "x"\n    return _DESIGN_NOTES\n',
        'def f():\n    _DESIGN_NOTES = "x"\n    return _DESIGN_NOTES',
        id="the-design-notes-below-the-top-level-stay",
    ),
    pytest.param(
        '_DESIGN_NOTES_2 = "x"\n',
        '_DESIGN_NOTES_2 = "x"',
        id="another-name-stays",
    ),
    pytest.param(
        'a, _DESIGN_NOTES = 1, 2\n',
        'a, _DESIGN_NOTES = 1, 2',
        id="a-name-in-a-tuple-of-targets-stays",
    ),
    # ---- strings that are data stay as they are
    pytest.param(
        'TEXT = """\n# not a comment\n\nlast\n"""\nx = 1\n',
        'TEXT = """\n# not a comment\n\nlast\n"""\nx = 1',
        id="a-triple-quoted-string-that-is-no-docstring-stays-with-its-hash-and-its-empty-line",
    ),
    pytest.param(
        'name = "x"\ntext = f"""\nHello {name}\n\n# not a comment\n"""\n',
        'name = "x"\ntext = f"""\nHello {name}\n\n# not a comment\n"""',
        id="an-f-string-over-several-lines-stays",
    ),
    pytest.param(
        "text = 'a \"\"\" b'\n# c\nx = 1\n",
        "text = 'a \"\"\" b'\nx = 1",
        id="triple-quotes-inside-an-ordinary-string-are-nothing",
    ),
    pytest.param(
        'def f():\n    """Doc."""\n    return """\n# data\n\nmore\n"""\n',
        'def f():\n    return """\n# data\n\nmore\n"""',
        id="a-docstring-goes-and-the-data-string-after-it-stays",
    ),
    # ---- the letters and the whitespace
    pytest.param(
        'def f():\n    """Žluťoučký kůň úpěl ďábelské ódy."""\n    return "žluť"  # řádek\n',
        'def f():\n    return "žluť"  # řádek',
        id="non-ascii-text-around-a-docstring",
    ),
    pytest.param(
        'def ž(): """Dok."""\n',
        "def ž(): ...",
        id="the-dots-after-a-name-with-a-diacritic-the-offsets-are-bytes",
    ),
    pytest.param(
        'class Č: """Dok."""\n',
        "class Č: ...",
        id="the-dots-after-a-class-with-a-diacritic",
    ),
    pytest.param(
        'def f():\n\t"""Doc."""\n\treturn 1\n',
        "def f():\n\treturn 1",
        id="a-docstring-indented-with-a-tab-goes",
    ),
    pytest.param(
        "x = 1\n\x0c\ny = 2\n",
        "x = 1\ny = 2",
        id="a-form-feed-line-is-an-empty-line",
    ),
    pytest.param(
        "x = 1 + \\\n    2\n",
        "x = 1 + \\\n    2",
        id="a-line-continued-with-a-backslash-stays",
    ),
    # ---- other statements
    pytest.param(
        "match x:\n    case 1:\n        # one\n        pass\n    case _:\n        pass\n",
        "match x:\n    case 1:\n        pass\n    case _:\n        pass",
        id="a-match-statement",
    ),
    # ---- the empty lines
    pytest.param(
        "import os\nimport sys\nx = 1\ny = 2\n",
        "import os\nimport sys\n\nx = 1\ny = 2",
        id="one-empty-line-after-the-imports",
    ),
    pytest.param(
        "import os\nimport sys\n",
        "import os\nimport sys",
        id="only-imports-no-empty-line",
    ),
    pytest.param(
        "x = 1\ny = 2\n",
        "x = 1\ny = 2",
        id="no-imports-no-empty-line",
    ),
    pytest.param(
        "def f():\n    return 1\n\n\ndef g():\n    return 2\n",
        "def f():\n    return 1\n\ndef g():\n    return 2",
        id="the-first-thing-being-a-function-gets-no-empty-line-before-it",
    ),
    pytest.param(
        '"""Doc."""\ndef f():\n    pass\n',
        "def f():\n    pass",
        id="a-function-after-a-docstring-is-the-first-thing",
    ),
    pytest.param(
        "import os\ndef f():\n    pass\n",
        "import os\n\ndef f():\n    pass",
        id="a-function-right-after-the-imports",
    ),
    pytest.param(
        "x = 1\nclass A:\n    pass\n",
        "x = 1\n\nclass A:\n    pass",
        id="a-class-after-code",
    ),
    pytest.param(
        "import functools\n\n# note\n@functools.cache\ndef f():\n    return 1\n\n@functools.cache\ndef g():\n    return 2\n",
        "import functools\n\n@functools.cache\ndef f():\n    return 1\n\n@functools.cache\ndef g():\n    return 2",
        id="a-decorated-function-the-empty-line-goes-before-the-decorator",
    ),
    pytest.param(
        "def f():\n    a = 1\n\n    b = 2\n\n\n    return a + b\n",
        "def f():\n    a = 1\n    b = 2\n    return a + b",
        id="the-empty-lines-inside-a-function-go",
    ),
    pytest.param(
        "x = [\n    1,\n\n    2,\n]\n",
        "x = [\n    1,\n    2,\n]",
        id="an-empty-line-inside-brackets-goes",
    ),
    pytest.param(
        "class A:\n    def f(self):\n        pass\n\n    def g(self):\n        pass\n",
        "class A:\n    def f(self):\n        pass\n    def g(self):\n        pass",
        id="the-methods-of-a-class-get-no-empty-line",
    ),
    # ---- nothing left
    pytest.param("", "", id="an-empty-text"),
    pytest.param("\n\n", "", id="only-empty-lines"),
    pytest.param("\ufeffx = 1\n", "x = 1", id="a-bom-at-the-start-goes"),
    pytest.param("\ufeff#!/usr/bin/env python\nx = 1\n", "x = 1", id="a-bom-before-the-shebang-goes"),
]


@pytest.mark.parametrize(("source", "expected"), CASES)
def test_the_code_that_is_left(source: str, expected: str) -> None:
    assert strip_python_source(source) == expected


@pytest.mark.parametrize(("source", "expected"), CASES)
def test_what_is_left_is_python_that_can_be_parsed(source: str, expected: str) -> None:
    ast.parse(strip_python_source(source))


@pytest.mark.parametrize(
    "source",
    [
        pytest.param("def f(:\n", id="a-broken-def"),
        pytest.param('x = """abc\n', id="an-unterminated-triple-quoted-string"),
        pytest.param("if x:\npass\n", id="a-missing-indentation"),
        pytest.param("x = (1,\n", id="an-open-bracket"),
        pytest.param("x = = 1\n", id="two-equal-signs"),
        pytest.param("\ufeffdef f(:\n", id="a-bom-and-a-broken-def"),
    ],
)
def test_a_text_that_is_not_python_raises_a_value_error_with_the_reason(source: str) -> None:
    with pytest.raises(ValueError) as caught:
        strip_python_source(source)

    assert str(caught.value) != ""


def test_the_value_error_comes_from_the_error_of_the_parser() -> None:
    with pytest.raises(ValueError) as caught:
        strip_python_source("def f(:\n")

    assert isinstance(caught.value.__cause__, SyntaxError)
