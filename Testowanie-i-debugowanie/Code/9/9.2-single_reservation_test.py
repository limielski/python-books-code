from places import Places

def test_reserve_two():
    places = Places(5)
    places.reserve(2)
    assert places.free == 3
