class BrokenBatch:
    def __init__(self):
        self._devices = ["Stanowisko A", "Stanowisko C"]
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._devices):
            raise StopIteration
        device = self._devices[self._index]
        self._index += 1
        return device


registry = BrokenBatch()

print("Pierwsza pętla:")
for m in registry:
    print(" ", m)  # Wypisze: Stanowisko A, Stanowisko C

print("Druga pętla:")
for m in registry:
    print(" ", m)  # NIE WYPISZE NIC! Licznik _index został na końcu!
