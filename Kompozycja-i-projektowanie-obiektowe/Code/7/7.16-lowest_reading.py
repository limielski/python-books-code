from sample_storage import SampleStore, consume


class ListReadings(SampleStore):
    def least(self):
        return min(self.snapshot(), key=lambda sample: sample.value,
                   default=None)


class NumberedReadings:
    def __init__(self):
        self._sequence = 0
        self._samples = {}

    def add(self, sample):
        self._sequence += 1
        self._samples[self._sequence] = sample

    def snapshot(self):
        return tuple(self._samples.values())

    def least(self):
        return min(self._samples.values(), key=lambda sample: sample.value,
                   default=None)

    def contains(self, sample):
        return any(item is sample for item in self._samples.values())

    def remove(self, sample):
        for slot, stored in self._samples.items():
            if stored is sample:
                break
        else:
            raise ValueError("Brak tego egzemplarza próbki")
        del self._samples[slot]


def choose_by_representation(store):
    return min(store._samples, key=lambda sample: sample.value)


def use_lowest(store, operation):
    sample = store.least()
    if sample is None:
        return None
    consume(store, sample, operation)
    return sample
