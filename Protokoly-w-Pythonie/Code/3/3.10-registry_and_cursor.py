from collections import deque
from itertools import product


class Registry:
    def __init__(self, entries):
        self._entries = dict.fromkeys(entries)

    def __iter__(self):
        return iter(self._entries)


def reading_source(pending):
    def read():
        if not pending:
            raise EOFError
        return int(pending.popleft())
    return read


def read_all(read):
    while True:
        try:
            value = read()
        except EOFError:
            return
        yield value


registry = Registry(["A", "B"])
assert list(product(registry, repeat=2)) == [
    ("A", "A"), ("A", "B"), ("B", "A"), ("B", "B"),
]
left, right = iter(registry), iter(registry)
start_left = next(left)
start_right = next(right)
if start_left != "A" or start_right != "A":
    raise AssertionError("Przejścia nie są niezależne")
print(list(registry), list(registry))

cursor = read_all(reading_source(deque(["10", "20"])))
assert iter(cursor) is cursor
print(list(cursor), list(cursor))
try:
    list(read_all(reading_source(deque(["uszkodzony odczyt"]))))
except ValueError:
    print("Błąd odczytu dotarł do klienta")
else:
    raise AssertionError("Błąd potraktowano jak koniec danych")
