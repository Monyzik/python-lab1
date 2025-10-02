from src.constants import OPERATORS
from src.exceptions import InvalidTypeOfNumber


def calculate(a: int | float, b: int | float, operator: str) -> int | float:
    """
    Вычисляет выражение a {operator} b
    :param a: Первый элемент
    :param b: Второй элемент
    :param operator: Арифметический оператор
    :return: Результат вычисления a {operator} b
    """
    if (operator == '/' or operator == '//' or operator == '%') and b == 0:
        raise ZeroDivisionError("Деление на ноль")
    if (operator == '%' or operator == '//') and (type(a) is float or type(b) is float):
        raise InvalidTypeOfNumber(operator, float)
    if operator not in OPERATORS:
        raise ValueError('Не найдено подходящего арифметического оператора')
    return OPERATORS[operator](a, b)
