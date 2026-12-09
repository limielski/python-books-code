class Identified:
    def label(self):
        return "T-01"


class Measured:
    def read(self):
        return 21.3


class MeasuringPoint(Identified, Measured):
    pass


point = MeasuringPoint()
print(point.label(), point.read())
print([cls.__name__ for cls in MeasuringPoint.__bases__])
print([cls.__name__ for cls in MeasuringPoint.__mro__])
