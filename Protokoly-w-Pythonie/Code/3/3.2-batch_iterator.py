class BatchIterator:
    def __init__(self, devices):
        self._devices = devices
        self._index = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self._index >= len(self._devices):
            # Sygnał dla pętli for, że dotarliśmy do końca!
            raise StopIteration
        device = self._devices[self._index]
        self._index += 1
        return device


class Batch:
    def __init__(self, name):
        self.name = name
        self._devices = []

    def add(self, device_name):
        self._devices.append(device_name)

    def __iter__(self):
        # Za każdym razem tworzymy NOWY iterator ustawiony na początek!
        return BatchIterator(self._devices)


registry = Batch("Wilki")
registry.add("Stanowisko A")
registry.add("Stanowisko C")
registry.add("Stanowisko B")

for device in registry:
    print(device)
