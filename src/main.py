from src.calculate_rpn import calculate_rpn
from src.convert_to_rpn import convert_to_rpn
from src.tokenizer import tokenize_char


def calculate_from_infix(string: str) -> int | float:
    """
    Считает результат выражения в инфиксной записи
    :param string: выражение в инфиксной записи
    :return: возвращает число - результат вычисления выражения
    """
    return calculate_rpn(convert_to_rpn(tokenize_char(string)))


def calculate_from_rpn(string: str) -> int | float:
    """
    Считает результат выражения в обратной польской нотации
    :param string: выражение в обратной польской нотации
    :return: возвращает число - результат вычисления выражения
    """
    return calculate_rpn(tokenize_char(string))


def main() -> None:
    """
    Считывает выражения от пользователя и вычисляет их результат.
    Завершиться когда пользователь введет 'exit' или '^D'
    :return: Ничего не возвращает
    """
    try:
        expression = input()
    except EOFError:
        return
    while expression.lower() != "exit":
        try:
            print(calculate_from_infix(expression))
        except Exception as exp:
            print(f"Не удалось посчитать из-за ошибки:\n{exp}")
        try:
            expression = input()
        except EOFError:
            return


if __name__ == "__main__":
    main()
