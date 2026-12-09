class Reading:
    def __init__(self, sensor, value):
        self.sensor = sensor
        self.value = value

    def __repr__(self):
        return f"Reading({self.sensor!r}, {self.value!r})"

a = Reading("A", 12)
b = Reading("A", 12)
print(a, b)
print(a == b)
