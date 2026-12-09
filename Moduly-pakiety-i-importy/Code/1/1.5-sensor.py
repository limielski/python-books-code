from kalibracja import adjust


class Sensor:
    def __init__(self, name):
        self.name = name

    def read(self, raw):
        return adjust(raw)
