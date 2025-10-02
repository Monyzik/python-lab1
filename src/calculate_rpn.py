from src.calculate import calculate
from src.check_right_bracket_sequences import check_right_bracket_sequences
from src.constants import BRACKETS
from src.exceptions import InvalidBracketSequence
from src.stack import Stack


def calculate_rpn(rpn: list) -> int | float:
    """
    Возвращает результат выражения rpn
    :param rpn: list с элементами, которые составляют обратную польскую нотацию
    :return: Результат выражения rpn
    """
    if not check_right_bracket_sequences(rpn):
        raise InvalidBracketSequence
    else:
        rpn = [i for i in rpn if i not in BRACKETS]
    stack = Stack()
    for i in rpn:
        if type(i) in [int, float]:
            stack.push(i)
        else:
            if i in ['~', '$'] and stack.end:
                stack.end.value = -stack.back()
                continue
            if len(stack) < 2:
                raise ValueError(f"Невозможно применить операцию {i}, недостаточно аргументов")
            a = stack.back()
            stack.pop_back()
            b = stack.back()
            stack.pop_back()
            stack.push(calculate(b, a, i))
    if len(stack) == 0:
        raise ValueError("Пустое выражение")
    if len(stack) > 1:
        raise ValueError(f"В результате вычисления осталось {len(stack)} неиспользованных элементов")
    return stack.back()
