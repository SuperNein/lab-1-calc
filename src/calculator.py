import re


TOKEN_RE = re.compile(r"""
    \s*
    (
        \d+(?:\.\d+)?
      | \.+\d+
      | \*\*
      | //
      | [%()+\-*/]
      | [\(\)]
      | [$~]
    )
""", re.VERBOSE)


def tokenize(expr: str) -> list:
    return [m.group(1) for m in TOKEN_RE.finditer(expr)]


