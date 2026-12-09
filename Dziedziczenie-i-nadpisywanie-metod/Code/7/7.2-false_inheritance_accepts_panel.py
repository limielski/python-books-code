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


class MisplacedPanel(Meter):
    def report(self):
        return f"Panel: {self.reading} wpisów"


panel = MisplacedPanel("P-01", 3)
print("Panel przeszedł sprawdzenie:", isinstance(panel, Meter))
print("Przed kalibracją:", panel.report())
service(panel)
print("Po kalibracji:", panel.report())
