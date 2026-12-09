from functools import cached_property


class Readings:
    def __init__(self, label, samples):
        self.label = label
        self._samples = tuple(samples)
        self.computations = 0

    @property
    def samples(self):
        return self._samples

    @cached_property
    def total(self):
        self.computations += 1
        return sum(self._samples)

    def replace(self, samples):
        self._samples = tuple(samples)
        vars(self).pop("total", None)


def main():
    data = Readings("A", [2, 3])
    print(data.total, data.total, data.computations)
    data.total = 99
    print(data.total, data.computations)
    del data.total
    print(data.total, data.computations)
    data.replace([10])
    print(data.total, data.computations)


if __name__ == "__main__":
    main()
