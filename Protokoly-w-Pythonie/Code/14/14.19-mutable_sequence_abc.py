from collections.abc import MutableSequence

class SampleBuffer(MutableSequence):
    def __init__(self, items=()):
        self._items = list(items)

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        return self._items[index]

    def __setitem__(self, index, value):
        self._items[index] = value

    def __delitem__(self, index):
        del self._items[index]

    def insert(self, index, value):
        self._items.insert(index, value)

buffer = SampleBuffer(["czujnik", "miernik"])
buffer.append("sonda")
buffer.reverse()
print(list(buffer))  # ['sonda', 'miernik', 'czujnik']
