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
pair = transform_all([2, 4], first)
single = transform_all([2], second)
via_function = transform_all([2], make_transform(2, 1))
if (pair, single, via_function) != ([5, 9], [1], [5]):
    raise AssertionError("Błędny wynik kalibracji")
initial_calls = first.calls
if (initial_calls, second.calls) != (2, 1):
    raise AssertionError("Błędna liczba wywołań")
first.gain = 3
updated = transform_all([2], first)
if updated != [7] or first.calls != initial_calls + 1:
    raise AssertionError("Błędna kalibracja po zmianie wzmocnienia")
assert callable(lambda: 0)  # Nie przyjmie argumentu podanego przez klienta.
print(first.calls, second.calls)
