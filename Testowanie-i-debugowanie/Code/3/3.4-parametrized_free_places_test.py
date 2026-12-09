import pytest

def free_places(occupied, capacity=5):
    return max(0, capacity - occupied)

@pytest.mark.parametrize(
    "occupied,expected",
    [(0, 5), (3, 2), (5, 0), (6, 0)],
)
def test_free_places(occupied, expected):
    assert free_places(occupied) == expected
