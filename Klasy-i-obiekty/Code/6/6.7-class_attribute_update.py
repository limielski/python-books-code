class MeasurementStation:
    precision = 2

    def __init__(self, label):
        self.label = label


first = MeasurementStation("A")
second = MeasurementStation("B")
class_data = vars(MeasurementStation)

first.precision = 4
print(first.precision, second.precision)

MeasurementStation.precision = 3
third = MeasurementStation("C")
print(first.precision, second.precision, third.precision)
print(class_data["precision"])

del first.precision
print(first.precision, "precision" in vars(first))
