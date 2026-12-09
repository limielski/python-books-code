class Meter:
    def __init__(self, label):
        self.label = label
        self.panel_line = self.describe()

    def describe(self):
        return self.label


class TemperatureMeter(Meter):
    def __init__(self, label, *, sensor):
        super().__init__(label)
        self.sensor = sensor

    def describe(self):
        return f"{self.label}/{self.sensor}"


try:
    TemperatureMeter("T-01", sensor="PT100")
except AttributeError as error:
    print(type(error).__name__)
