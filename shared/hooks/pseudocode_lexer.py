"""MkDocs hook: adds a ``pseudocode`` syntax-highlighting language.

Pygments has no pseudocode lexer, so this hook defines one and makes it
available to ``pymdownx.highlight``. Use it in any page with:

    ```pseudocode
    IF temperature > 25 THEN
        DISPLAY "Hot"
    END IF
    ```

Keywords are matched in UPPERCASE only, so ordinary words in a line
(e.g. "set the timer to zero") are not highlighted.
"""

from pygments.lexer import RegexLexer, words
from pygments.token import (
    Comment, Keyword, Name, Number, Operator, Punctuation, String, Text, Whitespace,
)
import pymdownx.highlight


class PseudocodeLexer(RegexLexer):
    name = "Pseudocode"
    aliases = ["pseudocode", "pseudo"]
    filenames = []

    tokens = {
        "root": [
            (r"\s+", Whitespace),
            (r"(//|#).*?$", Comment.Single),
            (r'"[^"\n]*"', String.Double),
            (r"'[^'\n]*'", String.Single),
            (r"\d+(\.\d+)?", Number),
            # Program structure, selection and loops
            (words((
                "BEGIN", "END", "IF", "THEN", "ELSE", "WHILE", "DO", "REPEAT",
                "UNTIL", "FOR", "EACH", "IN", "FROM", "TO", "BY", "STEP", "LOOP",
                "FOREVER", "FUNCTION", "PROCEDURE", "RETURN", "CALL", "CASE", "OF",
                "OTHERWISE", "AS", "WITH",
            ), prefix=r"\b", suffix=r"\b"), Keyword),
            # Actions: input/output and storing values
            (words((
                "DISPLAY", "PRINT", "OUTPUT", "INPUT", "GET", "READ", "WRITE",
                "SET", "INCREMENT", "DECREMENT", "ADD", "SUBTRACT", "CALCULATE",
                "COMPUTE", "WAIT", "PAUSE", "SHOW", "CLEAR",
            ), prefix=r"\b", suffix=r"\b"), Name.Builtin),
            (words(("AND", "OR", "NOT"), prefix=r"\b", suffix=r"\b"), Operator.Word),
            (words(("TRUE", "FALSE"), prefix=r"\b", suffix=r"\b"), Keyword.Constant),
            (r"[A-Za-z_]\w*(?=\()", Name.Function),
            (r"[A-Za-z_]\w*", Text),
            (r"←|<=|>=|!=|==|[=<>+\-*/%]", Operator),
            (r"[()\[\],.:;]", Punctuation),
            (r".", Text),
        ],
    }


_ALIASES = set(PseudocodeLexer.aliases)
_original_get_lexer_by_name = pymdownx.highlight.get_lexer_by_name


def _get_lexer_by_name(name, **options):
    if name.lower() in _ALIASES:
        return PseudocodeLexer(**options)
    return _original_get_lexer_by_name(name, **options)


def on_config(config, **kwargs):
    # Patch the lexer lookup that pymdownx.highlight uses.
    pymdownx.highlight.get_lexer_by_name = _get_lexer_by_name
    return config
