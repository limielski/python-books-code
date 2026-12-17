if not __debug__:
    raise RuntimeError("Ta próba wymaga asercji. Uruchom ją bez optymalizacji.")


class Meter:
    def __init__(self, label, reading):
        self.label = label
        self.reading = reading

    def calibrate(self, offset):
        self.reading += offset

    def report(self):
        return f"{self.label}: {self.reading}"


def service(meter):
    if not isinstance(meter, Meter):
        raise TypeError("Kalibracja jest dostępna tylko dla mierników")
    meter.calibrate(2)


class SensorLog:
    def __init__(self):
        self._entries = []

    def record(self, reading):
        self._entries.append(reading)

    def summary(self):
        return f"Liczba pomiarów: {len(self._entries)}"


class DiagnosticPanel:
    def __init__(self, log):
        self._log = log

    def report(self):
        return f"Panel: {self._log.summary()}"


log = SensorLog()
panel = DiagnosticPanel(log)
meter = Meter("T-01", 21)
log.record(meter.reading)
print(panel.report())

service(meter)
log.record(meter.reading)
print(panel.report())

before = panel.report()
try:
    service(panel)
except TypeError as error:
    print("Odmowa:", type(error).__name__)
else:
    raise AssertionError("Panel przyjęty do kalibracji")

assert panel.report() == before
print("Raport zachowany:", panel.report())
