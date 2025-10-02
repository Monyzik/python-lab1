class InvalidBracketSequence(Exception):
    def __init__(self) -> None:
        super().__init__("Неправильная скобочная последовательность")


class InvalidTypeOfNumber(Exception):
    def __init__(self, operator: str, number_type: type) -> None:
        super().__init__(f"Невозможно применить операцию {operator} к числам типа {number_type.__name__}")


class InvalidFloatNumberInput(Exception):
    def __init__(self) -> None:
        super().__init__("Неправильно записано вещественное число")
