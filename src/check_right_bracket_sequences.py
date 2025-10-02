from src.constants import BRACKETS, TOKEN, NUMBER_TYPES, OPERATORS
from src.stack import Stack


def check_right_bracket_sequences(tokens: list[TOKEN]) -> bool:
    """
    Проверяет правильность растравления скобок в выражении
    :param tokens: list - выражение
    :return: Возвращает true/false в зависимости от результата
    """
    brackets = [i for i in tokens if i in BRACKETS]
    stack = Stack()
    for bracket in brackets:
        if bracket == '(':
            stack.push(bracket)
        elif bracket == ')':
            if stack and stack.back() == '(':
                stack.pop_back()
            else:
                return False
    if len(stack) != 0:
        return False
    sequence: list[TOKEN] = []
    for token in [tk for tk in tokens if tk != '~']:
        if token == ')':
            while (len(sequence) >= 3 and type(sequence[-1]) in NUMBER_TYPES
                   and type(sequence[-3]) in NUMBER_TYPES and sequence[-2] in OPERATORS):
                sequence = sequence[:-3]
                sequence.append(1)
            num = sequence[-1]
            if type(num) not in NUMBER_TYPES:
                return False
            sequence.pop()
            if sequence[-1] == '(':
                sequence.pop()
                sequence.append(num)
            else:
                return False
        else:
            sequence.append(token)
    if '(' in sequence:
        return False
    return True
