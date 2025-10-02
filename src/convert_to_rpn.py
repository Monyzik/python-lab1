from src.constants import OPERATORS, OPERATIONS_PRIORITIES, TOKEN, BRACKETS
from src.exceptions import InvalidBracketSequence
from src.check_right_bracket_sequences import check_right_bracket_sequences
from src.stack import Stack


def check_right_operations_positions(tokens: list) -> bool:
    """
    Проверяет правильно ли расположены операторы (0 0 + -> false, 0 + 0 -> true)
    :param tokens: исходное выражение
    :return: true/false в зависимости от правильности расположения операторов
    """
    for i in range(1, len(tokens) - 1):
        if (tokens[i] in OPERATORS and (tokens[i + 1] != '(' and type(tokens[i + 1]) not in [float, int])
                and (tokens[i - 1] != ')' and type(tokens[i - 1]) not in [float, int])):
            return False
    return True


def convert_to_rpn(tokens: list[TOKEN]) -> list[TOKEN]:
    """
    Преобразование выражения в обратную польскую нотацию
    :param tokens: исходное выражение
    :return: выражение в обратной польской нотации
    """
    if not check_right_bracket_sequences(tokens):
        raise InvalidBracketSequence
    if not check_right_operations_positions(tokens):
        raise ValueError("Неправильно расположены операторы")
    output, stack = [], Stack()
    for token in tokens:
        if type(token) is not str:
            output.append(token)
        elif token in OPERATORS or token in ["~", "$"]:
            while stack and OPERATIONS_PRIORITIES[stack.back()] >= OPERATIONS_PRIORITIES[token]:
                output.append(stack.back())
                stack.pop_back()
            stack.push(token)
        elif token in BRACKETS:
            if token == '(':
                stack.push(token)
            else:
                while stack.back() != '(':
                    output.append(stack.back())
                    stack.pop_back()
                    if not stack:
                        raise InvalidBracketSequence
                stack.pop_back()
    while stack:
        if stack.back() == '(':
            raise InvalidBracketSequence
        output.append(stack.back())
        stack.pop_back()
    return output
