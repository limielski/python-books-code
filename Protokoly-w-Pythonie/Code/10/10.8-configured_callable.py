class Calibration:
    def __init__(self, offset, gain=1):
        self.offset = offset
        self.gain = gain
        self.calls = 0

    def __call__(self, raw):
        value = raw * self.gain + self.offset
        self.calls += 1
        return value


def make_transform(gain, offset):
    def transform(raw):
        return raw * gain + offset
    return transform


def transform_all(values, transform):
    return [transform(value) for value in values]


first = Calibration(offset=1, gain=2)
second = Calibration(offset=-1)
assert transform_all([2, 4], first) == [5, 9]
assert transform_all([2], second) == [1]
assert transform_all([2], make_transform(2, 1)) == [5]
initial_calls = first.calls
first.gain = 3
assert transform_all([2], first) == [7]
assert first.calls == initial_calls + 1
assert callable(lambda: 0)  # Nie przyjmie argumentu podanego przez klienta.
print(first.calls, second.calls)
