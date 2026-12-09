from dataclasses import dataclass


@dataclass
class Sample:
    name: str
    value: int


class SampleStore:
    def __init__(self):
        self._samples = []

    def add(self, sample):
        self._samples.append(sample)

    def snapshot(self):
        return tuple(self._samples)

    def contains(self, sample):
        return any(item is sample for item in self._samples)

    def remove(self, sample):
        for index, item in enumerate(self._samples):
            if item is sample:
                del self._samples[index]
                return
        raise ValueError("Brak tego egzemplarza próbki")


def consume(store, sample, effect):
    if not store.contains(sample):
        raise ValueError("Brak tego egzemplarza próbki")
    effect(sample)
    store.remove(sample)
