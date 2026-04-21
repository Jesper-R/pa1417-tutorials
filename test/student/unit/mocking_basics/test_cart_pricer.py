import pytest
from unittest.mock import MagicMock
from src.unit.mocking_basics.cart_pricer import CartPricer


@pytest.fixture
def price_service():
    mock = MagicMock()
    mock.get_price.return_value = 5.0
    return mock


def test_total_single_item(price_service):
    pricer = CartPricer(price_service)

    result = pricer.total("apple", 1)

    assert result == 5.0


def test_total_multiple_item(price_service):
    pricer = CartPricer(price_service)

    result = pricer.total("apple", 3)

    assert result == 15.0


def test_total_zero_quantity(price_service):
    pricer = CartPricer(price_service)

    result = pricer.total("apple", 0)

    assert result == 0