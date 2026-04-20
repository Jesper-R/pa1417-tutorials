import pytest
from src.unit.fixtures.stack import Stack

@pytest.fixture
def stack():

    s = Stack()
    s.push("item A")
    s.push("item B")
    s.push("item C")
    return s


def test_size(stack):
    result = stack.size()

    assert result == 3


def test_is_empty(stack):
    result = stack.is_empty()

    assert not result


def test_peek(stack):
    result = stack.peek()

    assert result == "item C"


def test_pop(stack):

    result = stack.pop()

    assert result == "item C"



def test_pop_decreases_size(stack):

    stack.pop()
    result = stack.size()

    assert result == 2


def test_pop_on_empty_stack():

    s = Stack()

    with pytest.raises(ValueError):
          s.pop()


def test_peek_on_empty_stack():

    s = Stack()

    with pytest.raises(ValueError):
        s.peek()