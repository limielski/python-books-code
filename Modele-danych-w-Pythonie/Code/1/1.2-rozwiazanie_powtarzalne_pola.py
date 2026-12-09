class Reading:
    def __init__(self, sensor, value):
        self.sensor = sensor
        self.value = value

    def __eq__(self, other):
        if type(other) is not type(self):
            return NotImplemented
        return (self.sensor, self.value) == (other.sensor, other.value)

print(Reading("A", 12) == Reading("A", 12))
print(Reading("A", 12) == Reading("B", 12))
