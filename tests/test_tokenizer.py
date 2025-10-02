import pytest

from src.exceptions import InvalidFloatNumberInput
from src.tokenizer import tokenize_char


def test_tokenize_char():
    assert tokenize_char("1 + 2.2 - 3 / 4 % 5 // 6") == [1, '+', 2.2, '-', 3, '/', 4, '%', 5, '//', 6]
    assert tokenize_char("(1 + 2.2)--2-+2") == ['(', 1, '+', 2.2, ')', '-', '~', 2, '-', 2]
    assert tokenize_char("2++") == [2, '+', '+']
    assert tokenize_char(".913213 /%") == [0.913213, '/', '%']
    assert (tokenize_char("5                                              3\t4 2*1 5-2**//+%")
            == [5, 3, 4, 2, '*', 1, 5, '-', 2, '**', "//", "+", "%"])
    assert tokenize_char("1--1") == [1, '-', '~', 1]


def test_syntax_error_tokenize():
    with pytest.raises(ValueError):
        tokenize_char("1 2 ^")
    with pytest.raises(ValueError):
        tokenize_char("#")

def test_invalid_float_number():
    with pytest.raises(InvalidFloatNumberInput):
        tokenize_char("2.2.")
    with pytest.raises(InvalidFloatNumberInput):
        tokenize_char("..2..")
    with pytest.raises(InvalidFloatNumberInput):
        tokenize_char("-(2..2)")
