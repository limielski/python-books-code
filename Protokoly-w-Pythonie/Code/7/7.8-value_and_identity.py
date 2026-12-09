from dataclasses import dataclass


@dataclass(frozen=True)
class Snapshot:
    label: str
    charge: int


class Registry:
    def __init__(self):
        self._items = []

    def add(self, item):
        if any(previous is item for previous in self._items):
            return False
        self._items.append(item)
        return True


first = Snapshot("S1", 75)
restored = Snapshot("S1", 75)
assert first == restored and first is not restored
assert first.__eq__(("S1", 75)) is NotImplemented
assert first != ("S1", 75)
registry = Registry()
assert registry.add(first)
assert not registry.add(first)
assert registry.add(restored)
print("Równe migawki mogą pochodzić z osobnych rejestracji")
