from dataclasses import FrozenInstanceError, dataclass, field


@dataclass(frozen=True)
class OrderKey:
    depot: str
    number: int
    description: str = field(compare=False)


first = OrderKey("N", 8, "oryginał")
restored = OrderKey("N", 8, "nowa etykieta")
assert first == restored and first is not restored
assert hash(first) == hash(restored)
assert {first: "przyjęte"}[restored] == "przyjęte"
try:
    first.number = 9
except FrozenInstanceError:
    assert first.number == 8
    print("Klucz odnaleziony, przypisanie odrzucone")
else:
    raise AssertionError("Przypisanie zmieniło klucz")
