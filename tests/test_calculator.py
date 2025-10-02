import pytest

from src.exceptions import InvalidBracketSequence, InvalidTypeOfNumber
from src.main import calculate_from_rpn, calculate_from_infix


def test_calculate_prn():
    assert calculate_from_rpn("7 2 3 * -") == 1
    assert calculate_from_infix("1--1") == 2
    assert calculate_from_infix("1-+1") == 0
    assert calculate_from_infix("(1.5 + .5) / 2") == 1
    assert calculate_from_infix("1 / (1 % 2)") == 1
    assert calculate_from_infix("(2 + 2) * 2") == 8
    assert calculate_from_infix("((((1+(+1)))*3)**2)//2%5") == 3
    assert calculate_from_infix("-(2 ** 2)") == -4
    assert calculate_from_infix("-(-(2 ** -2))") == 0.25
    assert calculate_from_infix("-(-(-1 * 2 ** 2))") == -4
    assert calculate_from_infix("(10 ** 3) - 7 * (3 % 2)") == 993
    assert calculate_from_infix("0 ** 0") == 1
    assert calculate_from_infix("1-(-(-1))") == 0
    assert calculate_from_infix("-1 ** 2") == 1



def test_divide_by_zero_exception():
    with pytest.raises(ZeroDivisionError):
        calculate_from_rpn("1 0 /")
    with pytest.raises(ZeroDivisionError):
        calculate_from_rpn("1 0 %")
    with pytest.raises(ZeroDivisionError):
        calculate_from_rpn("1 0 //")


def test_prn_syntax_exception():
    with pytest.raises(ValueError):
        calculate_from_rpn("1 + 2")
    with pytest.raises(ValueError):
        calculate_from_rpn("1 2 + 3")
    with pytest.raises(ValueError):
        calculate_from_rpn("1 2 + +")


def test_not_enough_arguments():
    with pytest.raises(ValueError):
        calculate_from_infix("2+-+3")
    with pytest.raises(ValueError):
        calculate_from_infix("1 + - 1")
    with pytest.raises(ValueError):
        calculate_from_infix("1+")


def test_invalid_type_of_number():
    with pytest.raises(InvalidTypeOfNumber):
        calculate_from_infix("(1.5 + .5) // 2")
    with pytest.raises(InvalidTypeOfNumber):
        calculate_from_infix("(1 / 1) % 2")


def test_prn_syntax_exception_incorrect_bracket():
    with pytest.raises(InvalidBracketSequence):
        calculate_from_rpn("1 2 + )")
    with pytest.raises(InvalidBracketSequence):
        calculate_from_infix("(1 2 +)")
    with pytest.raises(InvalidBracketSequence):
        calculate_from_infix("1 (+ 2)")
    with pytest.raises(InvalidBracketSequence):
        calculate_from_infix("1 + 2) + (3 * 4)")
    with pytest.raises(InvalidBracketSequence):
        calculate_from_infix("() 1 + 2")
    with pytest.raises(InvalidBracketSequence):
        calculate_from_infix("(2 3 - 6)(-5)")
    with pytest.raises(InvalidBracketSequence):
        calculate_from_infix("(2 3 - 6)")
