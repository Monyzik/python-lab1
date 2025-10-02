import pytest

from src.stack import Stack


def test_stack_init() -> None:
    assert str(Stack()) == ""
    assert str(Stack(1, 2, 3, 4, 5)) == "1 2 3 4 5"
    assert str(Stack(-1, -2, 11, 19, -19)) == "-1 -2 11 19 -19"


def test_stack_push() -> None:
    stack = Stack()
    stack.push(1)
    assert stack == Stack(1)
    stack.push("2")
    assert stack == Stack(1, "2")
    stack.push(3.1)
    assert stack == Stack(1, "2", 3.1)


def test_stack_pop() -> None:
    stack = Stack(1, 2, 3, 4, 5, 6)
    stack.pop_back()
    assert stack == Stack(1, 2, 3, 4, 5)
    for i in range(5):
        stack.pop_back()
    assert stack == Stack()
    with pytest.raises(IndexError):
        stack.pop_back()


def test_stack_len() -> None:
    stack = Stack(1, 2, 3, 4, 5)
    assert len(stack) == 5
    stack = Stack()
    assert len(stack) == 0
