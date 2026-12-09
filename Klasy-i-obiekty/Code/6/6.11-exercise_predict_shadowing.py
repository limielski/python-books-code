class Display:
    precision = 1

    def __init__(self, label):
        self.label = label
        self.records = []


first = Display("A")
second = Display("B")

first.precision = 4
Display.precision = 2
first.records.append(42)
print(first.precision, second.precision)

third = Display("C")
print(first.records, second.records, third.records)

del first.precision
print(first.precision, third.precision, "precision" in vars(first))
