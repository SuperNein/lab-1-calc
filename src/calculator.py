import operator

from src.exceptions import CalcError
import src.constants as const


OPERATORS = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
    '%': operator.mod,
    '//': operator.floordiv,
    '**': operator.pow
}


def calc(expr: str) -> float:
    """
    Calculates the expression.
    :return: value of expression.
    """
    expr = expr.replace('(', '( ').replace(')', ' )')
    stack: list[float] = []
    brackets_stack: list[list] = []

    for data in expr.split():

        if data in OPERATORS:
            if brackets_stack:
                if len(brackets_stack[-1]) < 3:
                    raise CalcError('Not enough operands')
                
                op2, op1 = brackets_stack[-1].pop(), brackets_stack[-1].pop()
                res = OPERATORS[data](op1, op2)
                brackets_stack[-1].append(res)

            else:
                if len(stack) < 2:
                    raise CalcError('Not enough operands')
                
                op2, op1 = stack.pop(), stack.pop()
                res = OPERATORS[data](op1, op2)
                stack.append(res)

        elif data in {'(', '+(', '-('}:
            if data == '-(':
                brackets_stack.append(['-('])
            else:
                brackets_stack.append(['('])

        elif data == ')':
            if brackets_stack:
                if len(brackets_stack[-1]) == 2:
                    res = brackets_stack[-1][-1]
                    if brackets_stack[-1][0] == '-(':
                        res = -res
                    del brackets_stack[-1]
                    
                    if brackets_stack:
                        brackets_stack[-1].append(res)
                    else:
                        stack.append(res)
                else:
                    raise CalcError('Not enough operators')
            else:
                raise CalcError('Wrong amount of brackets')
        
        else:
            if len(data) > const.MAX_DIGITS:
                raise CalcError(f'Operand of length {len(data)} \
                                is longer than the maximum {const.MAX_DIGITS}')

            try:
                token = float(data)
            except ValueError:
                raise CalcError(f'Wrong token: {data}')

            if brackets_stack:
                brackets_stack[-1].append(token)
            else:
                stack.append(token)
        
    if len(stack) != 1:
        raise CalcError('Not enough operators')
    
    if brackets_stack:
        raise CalcError('Wrong amount of brackets')

    return round(stack[-1], const.ROUNDING_DIGITS)
