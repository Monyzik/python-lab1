from src.constants import TOKEN, BRACKETS, OPERATORS
from src.exceptions import InvalidFloatNumberInput


def check_is_unary_sign(expr: str, tokens: list[TOKEN], i: int) -> bool:
    """
    Проверяет являться ли элемент унарным оператором
    :param expr: Строка с выражением
    :param tokens: Уже обработанные действия
    :param i: Текущий элемент
    :return: Возвращает true или false
    """
    length = len(expr)
    if expr[i] == '~' or expr[i] == '$':
        return True
    if i + 1 < length and expr[i] in ['-', '+']:
        if ((expr[i + 1] == '(' or expr[i + 1].isdigit()) and
                (len(tokens) == 0 or tokens[-1] in OPERATORS or tokens[-1] == '(')):
            return True
    return False

def tokenize_char(expr: str) -> list[TOKEN]:
    """
    Разделяет строку на отдельные элементы
    :param expr: Строка с выражением
    :return: list в котором все символы поделены по действиям
    """
    tokens: list[TOKEN] = []
    length = len(expr)
    i = 0
    while i < len(expr):
        if expr[i].isspace() or expr[i] == '\t':
            i += 1
        elif check_is_unary_sign(expr, tokens, i):
            if expr[i] == '-' or expr[i] == '~':
                tokens.append('~')
                i += 1
            if expr[i] == '+' or expr[i] == '$':
                i += 1
        elif expr[i].isdigit() or expr[i] == '.':
            res = ''
            while i < length and (expr[i].isdigit() or expr[i] == '.'):
                res += expr[i]
                i += 1
            if res.count('.') == 1:
                tokens.append(float(res))
            elif res.count('.') == 0:
                tokens.append(int(res))
            else:
                raise InvalidFloatNumberInput
        elif i + 1 < length and (expr[i] + expr[i + 1]) in OPERATORS:
            tokens.append(expr[i] + expr[i + 1])
            i += 2
        elif expr[i] in OPERATORS:
            tokens.append(expr[i])
            i += 1
        elif expr[i] in BRACKETS:
            tokens.append(expr[i])
            i += 1
        else:
            raise ValueError(f"Неизвестный символ: {expr[i]}")
    return tokens
