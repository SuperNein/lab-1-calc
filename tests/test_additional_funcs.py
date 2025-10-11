import pytest

from src.calculator import is_digit, is_int


@pytest.mark.parametrize('num', [
    '12', '1.56', '.93', '0', '0.00', '321.2', '2.000'
])
def test_tokenize_true(num):
    assert is_digit(num)


@pytest.mark.parametrize('num', [
    '+', '-', '**', ')', '%'
])
def test_tokenize_false(num):
    assert not is_digit(num)


@pytest.mark.parametrize('num', [
    '12', '56', '93', '0', '0', '321.2', '2.000'
])
def test_tokenize_true(num):
    assert is_digit(num)
