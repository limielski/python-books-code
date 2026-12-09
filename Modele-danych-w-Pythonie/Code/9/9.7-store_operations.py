from dataclasses import dataclass


@dataclass(frozen=True)
class StockView:
    count: int


class Store:
    def __init__(self) -> None:
        self._count = 0

    def add(self, count: int) -> None:
        self._validate(count)
        self._count += count

    def take(self, count: int) -> bool:
        self._validate(count)
        if count > self._count:
            return False
        self._count -= count
        return True

    def view(self) -> StockView:
        return StockView(self._count)

    @staticmethod
    def _validate(count: int) -> None:
        if type(count) is not int or count <= 0:
            raise ValueError("Oczekiwano dodatniej liczby całkowitej")


store = Store()
store.add(4)
before = store.view()
assert not store.take(5)
assert store.view() == before
try:
    store.add(True)
except ValueError:
    assert store.view() == before
else:
    raise AssertionError("Przyjęto bool jako liczbę sztuk")
assert store.take(1)
assert store.view() == StockView(3) and before == StockView(4)
print("Stan teraz:", store.view(), "wcześniejsza migawka:", before)
