class Report:
    def sections(self, *, precision=1):
        return ["nagłówek"]


class MeasurementReport(Report):
    def sections(self, *, precision=1):
        return [*super().sections(precision=precision), "pomiar"]


class CalibrationReport(Report):
    def sections(self, *, precision=1):
        return [
            *super().sections(precision=precision),
            f"kalibracja ({precision})",
        ]


class IncompatibleCalibrationReport(Report):
    def sections(self):
        return [*super().sections(), "kalibracja"]


class QualityReport(MeasurementReport, CalibrationReport):
    pass


class BrokenReport(MeasurementReport, IncompatibleCalibrationReport):
    pass


print(QualityReport().sections(precision=2))
try:
    BrokenReport().sections(precision=2)
except TypeError as error:
    print(type(error).__name__)
