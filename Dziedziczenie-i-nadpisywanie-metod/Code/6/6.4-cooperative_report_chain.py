class Report:
    def sections(self):
        return ["nagłówek"]


class MeasurementReport(Report):
    def sections(self):
        return [*super().sections(), "pomiar"]


class CalibrationReport(Report):
    def sections(self):
        return [*super().sections(), "kalibracja"]


class QualityReport(MeasurementReport, CalibrationReport):
    pass


class ReorderedReport(CalibrationReport, MeasurementReport):
    pass


print(QualityReport().sections())
print(ReorderedReport().sections())
