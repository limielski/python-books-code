class MeasurementStation:
    unit = "mV"

    def __init__(self, label):
        self.label = label
        self.records = []


first = MeasurementStation("A")
second = MeasurementStation("B")
print(first.records == second.records, first.records is second.records)

first.records.append(42)
second.records.append(58)
print(first.records, second.records)

first.records.clear()
print(first.records, second.records)
print(first.unit, second.unit)
