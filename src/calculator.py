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


def calc(expr: str) -> float:
    """
    Calculates the expression.
    :return: value of expression.
    """
    tokens = tokenize(expr)
    stack: list[float] = []

    for data in tokens:
        
        if is_digit(data):
            stack.append(float(data))

        elif data in OPERATORS:
            if len(stack) < 2:
                raise CalcError('Not enough operands')
            
            op2, op1 = stack.pop(), stack.pop()
            res = OPERATORS[data](op1, op2)
            stack.append(res)

        elif data in '()':
            pass
        
        elif data in '$~':
            pass
        
        
    if len(stack) != 1:
        raise CalcError('Not enough operators')
    
    return stack[-1]