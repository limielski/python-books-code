class SampleArchive:
    def __init__(self, samples):
        self._samples = tuple(samples)

    def __iter__(self):
        yield from self._samples

    def __len__(self):
        return len(self._samples)

    def __repr__(self):
        return f"{type(self).__name__}(count={len(self)})"


archive = SampleArchive(["A-01", "A-02", "B-01"])
print(repr(archive))          # SampleArchive(count=3)
print("A-01" in archive)      # True
first, second, *rest = archive
print(first, second, rest)   # A-01 A-02 ['B-01']
print(list(archive))         # ['A-01', 'A-02', 'B-01']
