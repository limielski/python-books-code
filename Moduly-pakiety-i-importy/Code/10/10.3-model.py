class Meter:
    def __init__(self, station, offset):
        self.station = station
        self.offset = offset
        self.readings = []

    def record(self, raw):
        corrected = raw + self.offset
        self.readings.append(corrected)
        return corrected
