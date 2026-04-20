import pytest
from src.unit.fixtures.shopping_cart import ShoppingCart

@pytest.fixture
def empty_cart():
    ec = ShoppingCart()

    return ec


@pytest.fixture
def stocked_cart():
    st = ShoppingCart()

    st.add_item("Item A", 5)
    st.add_item("Item B", 10)
    st.add_item("Item C", 3)

    return st


def test_item_count_stocked(stocked_cart):

    result = stocked_cart.item_count()

    assert result == 3


def test_item_count_empty(empty_cart):

    result = empty_cart.item_count()

    assert result == 0


def test_is_empty_stocked(stocked_cart):

    assert not stocked_cart.is_empty()


def test_is_empty_empty(empty_cart):

    assert empty_cart.is_empty()


def test_add_item_empty_cart(empty_cart):

    empty_cart.add_item("Item D", 15)

    assert not empty_cart.is_empty()


def test_add_item_stocked_cart(stocked_cart):
    stocked_cart.add_item("Item C", 2)

    assert stocked_cart.total() == 17


def test_remove_item(stocked_cart):

    stocked_cart.remove_item("Item A")

    assert stocked_cart.item_count() == 2


def test_remove_nonexistent_item_raises(empty_cart):

    with pytest.raises(ValueError):
        empty_cart.remove_item("Item A")


def test_total_sum_empty(empty_cart):
    
    result = empty_cart.total()

    assert result == 0


def test_total_sum_stocked(stocked_cart):

    result = stocked_cart.total()

    assert result == 18
