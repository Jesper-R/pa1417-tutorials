import pytest
from src.unit.fixtures.playlist import Playlist


# TODO: Write tests for Playlist.



    # AAA

    # Arrange
    # Act
    # Assert

@pytest.fixture
def playlist():
    p = Playlist("My mix")
    p.add_track("Track A")
    p.add_track("Track B")
    p.add_track("Track C")
    return p

def test_track_count(playlist):
    # Arrange
    # playlist = make_playlist()
    # (handled by fixtured instead now)

    # Act
    result = playlist.track_count()

    # Assert
    assert result == 3


def test_contains_existing_track(playlist):
    # Arrange
    # Act
    result = playlist.contains("Track A")
    # Assert
    assert result



def test_contains_missing_track(playlist):
    result = playlist.contains("Track D")
    assert not result


def test_remove_track_decreases_count(playlist):

    playlist.remove_track("Track A")
    result = playlist.track_count()

    assert result == 2



def test_remove_nonexistent_track_raises(playlist):

    with pytest.raises(ValueError):
        playlist.remove_track("Track D")

