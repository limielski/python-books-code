class MeasurementStation:
    records = []

    def __init__(self, label):
        self.label = label


first = MeasurementStation("A")
second = MeasurementStation("B")

print(first.records == second.records)
print(first.records is second.records)
print(first.records is MeasurementStation.records)
print("records" in vars(first), "records" in vars(second))
