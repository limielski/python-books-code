class FahrenheitMeter:
    def __init__(self, value):
        self.value = value

    def sample(self):
        return self.value


meter = FahrenheitMeter(68.0)
assert meter.sample() == 68.0
