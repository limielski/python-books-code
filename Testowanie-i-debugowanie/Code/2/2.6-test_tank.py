class Tank:
    def __init__(self, level):
        self.level = level
        self.operations = []

    def drain(self, amount):
        self.level -= amount
        self.operations.append(amount)


def test_drain_reduces_level_by_requested_amount():
    tank = Tank(90)

    tank.drain(25)

    assert tank.level == 65


def test_drain_leaves_the_other_tank_untouched():
    first = Tank(100)
    second = Tank(100)

    second.drain(12)

    assert (first.level, second.level) == (100, 88)
    assert first is not second
    assert first.operations == []
    assert second.operations == [12]
    assert first.operations is not second.operations
