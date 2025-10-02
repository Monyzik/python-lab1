import operator

OPERATORS = {"+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv,
             "**": operator.pow, "//": operator.floordiv, "%": operator.mod}
BRACKETS = ["(", ")"]
OPERATIONS_PRIORITIES = {"(": -1, ")": -1, "~": 4, "$": 4, "**": 3, "*": 2, "//": 2, "%": 2, "/": 2, "-": 1, "+": 1}
NUMBER_TYPES = [int, float]
TOKEN = int | float | str
