if not __debug__:
    raise RuntimeError("Ta próba wymaga asercji. Uruchom ją bez optymalizacji.")


class Report:
    def report(self):
        return "raport podstawowy"


class MeasurementReport(Report):
    def report(self):
        return "pomiar"


class CalibrationReport(Report):
    def report(self):
        return "kalibracja"


class QualityReport(MeasurementReport, CalibrationReport):
    pass


class ReorderedReport(CalibrationReport, MeasurementReport):
    pass


for report_type in (QualityReport, ReorderedReport):
    order = report_type.__mro__
    print([cls.__name__ for cls in order])
    print(report_type().report())
    assert order.count(Report) == 1
