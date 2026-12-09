class MemoryLog:
    def __init__(self):
        self.messages = []

    def write(self, message):
        self.messages.append(message)


class MeasurementReport:
    def __init__(self):
        self.log = MemoryLog()

    def publish(self, value):
        self.log.write(f"Temperatura: {value} C")


report = MeasurementReport()
report.publish(20)
assert report.log.messages == ["Temperatura: 20 C"]
