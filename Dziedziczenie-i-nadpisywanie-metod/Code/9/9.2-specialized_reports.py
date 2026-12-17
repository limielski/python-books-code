class Meter:
    def __init__(self, label):
        self.label = label

    def report(self):
        return self.label


class TemperatureMeter(Meter):
    def __init__(self, label, *, calibration_points=None):
        super().__init__(label)
        if calibration_points is None:
            self.calibration_points = []
        else:
            self.calibration_points = list(calibration_points)

    def report(self):
        return f"{self.label}: kalibracja {len(self.calibration_points)}"


class PressureMeter(Meter):
    def __init__(self, label, *, inspection_notes=None):
        super().__init__(label)
        if inspection_notes is None:
            self.inspection_notes = []
        else:
            self.inspection_notes = list(inspection_notes)

    def report(self):
        return f"{self.label}: uwagi {len(self.inspection_notes)}"


points = [0, 100]
temperature = TemperatureMeter("T-01", calibration_points=points)
pressure = PressureMeter("P-01")
points.append(50)
for meter in (temperature, pressure, Meter("M-01")):
    print(meter.report())
