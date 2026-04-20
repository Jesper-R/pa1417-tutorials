import pytest
from src.unit.parameterization.day_type import day_type


# TODO: Write tests for day_type(day).

@pytest.mark.parametrize("day, expected", [
    ("Monday",      "weekday"),
    ("Tuesday",     "weekday"),
    ("Wednesday",   "weekday"),
    ("Thursday",    "weekday"),
    ("Friday",      "weekday"),
    ("Saturday",    "weekend"),
    ("Sunday",      "weekend"),
])

def test_day_type(day, expected):
    
    result = day_type(day)

    assert result == expected


def test_invalid_day_raises():

    with pytest.raises(ValueError):
        day_type("Funday")