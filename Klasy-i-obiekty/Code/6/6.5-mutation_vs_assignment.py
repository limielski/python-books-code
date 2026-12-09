class MeasurementStation:
    records = []

    def __init__(self, label):
        self.label = label


first = MeasurementStation("A")
second = MeasurementStation("B")

first.records.append(42)
print(first.records, second.records, MeasurementStation.records)

first.records = [45]
print(first.records, second.records, MeasurementStation.records)
print(first.records is MeasurementStation.records)

second.records.append(58)
print(first.records, second.records)

del first.records
print(first.records, first.records is MeasurementStation.records)
