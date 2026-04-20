import pytest
from src.unit.asserts.age_classifier import classify_age




def test_infant():
    # Arrange
    # (nothing to set up)
    # Act
    result = classify_age(2)
    # Assert
    assert result == "infant"

    
def test_child():
    # Arrange
    # (nothing to set up)
    # Act
    result = classify_age(11)
    # Assert
    assert result == "child"


def test_teenager():
    # Arrange
    # (nothing to set up)
    # Act
    result = classify_age(15)
    # Assert
    assert result == "teenager"


def test_adult():
    # Arrange
    # (nothing to set up)
    # Act
    result = classify_age(50)
    # Assert
    assert result == "adult"


def test_senior():
    # Arrange
    # (nothing to set up)
    # Act
    result = classify_age(65)
    # Assert
    assert result == "senior"


def test_negative_age_raises():
    # Arrange
    exception_was_raised = False
    # Act
    try:
        classify_age(-1)
    except ValueError:
        exception_was_raised = True
    # Assert
    assert exception_was_raised