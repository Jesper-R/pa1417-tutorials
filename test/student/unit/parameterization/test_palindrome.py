import pytest
from src.unit.parameterization.palindrome import is_palindrome


@pytest.mark.parametrize("testObj, expected", [
    ("racecar",     True),
    ("Racecar",     False),
    ("a",           True),
    ("world",       False),
    ("",            True),
])


def test_palindrome(testObj, expected):
    result = is_palindrome(testObj)

    assert result == expected