class CelsiusAdapter:
    def __init__(self, meter):
        self.meter = meter

    def read_celsius(self):
        try:
            value = self.meter.sample()
        except TimeoutError as exc:
            raise ReadingUnavailable("Brak odczytu") from exc
        return (value - 32) * 5 / 9
