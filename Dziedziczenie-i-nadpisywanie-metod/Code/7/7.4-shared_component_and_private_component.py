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


shared_log = SensorLog()
first = DiagnosticPanel(shared_log)
second = DiagnosticPanel(shared_log)
separate = DiagnosticPanel(SensorLog())

shared_log.record(21)
print(first.report())
print(second.report())
print(separate.report())
