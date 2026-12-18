class NumberedBox:
    def __init__(self):
        self._next_number = 1
        self._slots = {}

    def put(self, item):
        number = self._next_number
        self._next_number += 1
        self._slots[number] = item
        return number

    def entries(self):
        return tuple(self._slots.items())

    def position(self, sample):
        for number, item in self._slots.items():
            if item is sample:
                return number
        raise KeyError("Nieznany egzemplarz")

    def take(self, number):
        return self._slots.pop(number)


class BoxAdapter:
    def __init__(self, box):
        self._box = box

    def add(self, sample):
        self._box.put(sample)

    def snapshot(self):
        return tuple(item for _, item in self._box.entries())

    def contains(self, sample):
        return any(item is sample for item in self.snapshot())

    def remove(self, sample):
        try:
            number = self._box.position(sample)
        except KeyError as error:
            raise ValueError("Brak tego egzemplarza próbki") from error
        self._box.take(number)
