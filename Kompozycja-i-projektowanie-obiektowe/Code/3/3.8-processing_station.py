from sample_storage import consume


class ProcessingStation:
    def __init__(self, store):
        self.store = store
        self.value = 0

    def set_value(self, value):
        if type(value) is not int:
            raise TypeError("Odczyt musi być liczbą całkowitą")
        if not 0 <= value <= 100:
            raise ValueError("Odczyt poza zakresem")
        self.value = value

    def process(self, sample, operation):
        consume(self.store, sample, lambda item: operation.apply(self, item))


class Calibration:
    def __init__(self, offset):
        self.offset = offset

    def apply(self, station, sample):
        station.set_value(sample.value + self.offset)


class ReferenceReading:
    def apply(self, station, sample):
        station.set_value(sample.value)


class PartialFailure:
    def apply(self, station, sample):
        station.set_value(sample.value)
        raise OSError("zapis zewnętrzny nie powiódł się")
