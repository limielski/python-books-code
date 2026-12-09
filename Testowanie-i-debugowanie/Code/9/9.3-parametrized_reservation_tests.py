import pytest
from places import Places

@pytest.mark.parametrize("capacity,count,expected", [
    (5, 2, 3),
    (1, 1, 0),
])
def test_reservation(capacity, count, expected):
    places = Places(capacity)
    places.reserve(count)
    assert places.free == expected

@pytest.fixture
def five_places():
    return Places(5)

@pytest.mark.parametrize("count", [6, 0, -1])
def test_refused_reservation(five_places, count):
    with pytest.raises(ValueError):
        five_places.reserve(count)
    assert five_places.free == 5
