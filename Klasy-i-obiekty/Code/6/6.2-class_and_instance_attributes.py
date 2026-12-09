class MeasurementStation:
    unit = "mV"

    def __init__(self, label):
        self.label = label


first = MeasurementStation("A")
second = MeasurementStation("B")

print("Klasa:", MeasurementStation.unit)
print(first.label, first.unit)
print(second.label, second.unit)
