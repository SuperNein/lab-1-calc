import operator

from src.exceptions import CalcError


OPERATORS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '%': operator.mod,
    '//': operator.floordiv,
    '**': operator.pow
}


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
    expr = expr.replace('(', '( ').replace(')', ' )')
    stack: list[float] = []

    for data in expr.split():

        if data in OPERATORS:
            if len(stack) < 2:
                raise CalcError('Not enough operands')
            
            op2, op1 = stack.pop(), stack.pop()
            res = OPERATORS[data](op1, op2)
            stack.append(res)

        elif data in '()':
            pass
        
        else:
            try:
                stack.append(float(data))
            except ValueError:
                raise CalcError(f'Wrong token: {data}')
        
    if len(stack) != 1:
        raise CalcError('Not enough operators')
    
    return stack[-1]