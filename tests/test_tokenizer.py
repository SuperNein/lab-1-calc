import pytest

from src.tokenizer import tokenize


@pytest.mark.parametrize('inp, outp', [
    (
        '$11 - .4**5 + ~(8 // 3)',
        ['$', '11', '-', '.4', '**', '5', '+', '~', '(', '8', '//', '3', ')']
    )
])
def test_tokenize_true(inp, outp):
    assert tokenize(inp) == outp
