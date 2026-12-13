import pytest

from algo.struct import Stack


def test_stack_push():
    stack = Stack()
    numbers = [11, 17, 20, 21, 13, 101, 999, -2, -129, 191]

    for number in numbers:
        stack.push(number)
    assert len(stack) == 10
    assert bool(stack)


def test_stack_empty():
    stack = Stack()
    assert len(stack) == 0
    assert not stack


def test_stack_pop():
    stack = Stack()
    numbers = [11, 17, 20, 21, 13, 101, 999, -2, -129, 191]

    for number in numbers:
        stack.push(number)

    assert stack.pop() == 191
    assert stack.pop() == -129
    assert stack.pop() == -2
    assert stack.pop() == 999
    assert len(stack) == 6
    assert stack.pop() == 101
    assert len(stack) == 5

def test_stack_peek():
    stack = Stack()
    numbers = [11, 17, 20, 21, 13, 101, 999, -2, -129, 191]

    for number in numbers:
        stack.push(number)

    assert stack.peek() == 191
    assert stack.pop() == 191
    assert stack.peek() == -129
    assert len(stack) == 9


def test_stack_pop_all():
    stack = Stack()
    numbers = [11, 17, 20, 21, 13, 101, 999, -2, -129, 191]

    for number in numbers:
        stack.push(number)

    for number in numbers[::-1]:
        assert stack.pop() == number

    assert len(stack) == 0
    assert not stack


def test_stack_empty_out():
    stack = Stack()

    with pytest.raises(IndexError):
        stack.pop()

    with pytest.raises(IndexError):
        stack.peek()