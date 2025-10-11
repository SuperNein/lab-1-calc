import re
import operator

from src.exceptions import CalcError


TOKEN_RE = re.compile(r"""
    \s*
    (
        \d+(?:\.\d+)?
      | \.+\d+
      | \*\*
      | //
      | [%()+\-*/]
      | [$~]
    )
""", re.VERBOSE)

OPERATORS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '%': operator.mod,
    '//': operator.floordiv,
    '**': operator.pow
}


def tokenize(expr: str) -> list[str]:
    """
    Convert an expression to a list of tokens.
    :return: list of tokens.
    """
    return [m.group(1) for m in TOKEN_RE.finditer(expr)]


def is_digit(num: str) -> bool:
    """
    Check that all characters in the string are digits or floating point\
      and there is at least one character in the string.
    :return: true if the string can be convert to int or float. \
      False otherwise.
    """
    try:
        float(num)
        return True
    except ValueError:
        return False


def is_int(num: str) -> bool:
    """
    Check if can string be convertes to int.
    :return: true if the string can be convert to int. \
      False otherwise.
    """
    try:
        int(num)
        return True
    except ValueError:
        return False

