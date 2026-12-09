class MeasurementStation:
    records = []

    def __init__(self, label):
        self.label = label


first = MeasurementStation("A")
second = MeasurementStation("B")

first.records.append(42)
print(first.label, first.records)
print(second.label, second.records)

second.records.append(58)
print(first.records, second.records)
