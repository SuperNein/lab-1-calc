import pytest

from src.calculator import calc
from src.exceptions import CalcError

@pytest.mark.parametrize('expr, res', [
    ('2 3 +', 5),
    ('2.5 9 + 34 ** 11.2 4 // %', (2.5 + 9)**34 // 11.2 % 4)
])
def test_calc_wo_brackets(expr, res):
    assert calc(expr) == res


@pytest.mark.parametrize('expr, exception', [
    ('2 3 4 +', CalcError),
    ('1 5 + -', CalcError),
    ('42 1 3 + 4 - /', ZeroDivisionError)
])
def test_calc_exceptions(expr, exception):
    with pytest.raises(exception):
        calc(expr)
