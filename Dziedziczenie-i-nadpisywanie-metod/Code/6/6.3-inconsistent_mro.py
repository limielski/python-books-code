class Measurement:
    pass


class Calibration:
    pass


class FirstPlan(Measurement, Calibration):
    pass


class SecondPlan(Calibration, Measurement):
    pass


class ImpossibleReport(FirstPlan, SecondPlan):
    pass
