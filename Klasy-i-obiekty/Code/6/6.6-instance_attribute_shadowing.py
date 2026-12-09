class MeasurementStation:
    unit = "mV"

    def __init__(self, label):
        self.label = label


first = MeasurementStation("A")
second = MeasurementStation("B")

print("unit" in vars(first), "unit" in vars(MeasurementStation))

first.unit = "V"
print(first.unit, second.unit, MeasurementStation.unit)
print("unit" in vars(first), "unit" in vars(second))
print(vars(first)["unit"], vars(MeasurementStation)["unit"])
