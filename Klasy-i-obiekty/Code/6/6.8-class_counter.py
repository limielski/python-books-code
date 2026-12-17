class MeasurementStation:
    created_count = 0

    def __init__(self, label):
        self.label = label
        MeasurementStation.created_count += 1


first = MeasurementStation("A")
second = MeasurementStation("B")
print(MeasurementStation.created_count,
      first.created_count, second.created_count)

first.created_count += 10
print(MeasurementStation.created_count,
      first.created_count, second.created_count)

third = MeasurementStation("C")
print(MeasurementStation.created_count,
      first.created_count, third.created_count)

del first.created_count
print(first.created_count)
