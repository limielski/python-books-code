class Report:
    def sections(self):
        return ["nagłówek"]


class MeasurementReport(Report):
    def sections(self):
        return [*super().sections(), "pomiar"]


class CalibrationReport(Report):
    def sections(self):
        return [*super().sections(), "kalibracja"]


class FilteredReport(Report):
    def sections(self):
        return ["tylko filtr"]


class QualityReport(MeasurementReport, FilteredReport, CalibrationReport):
    pass


print([cls.__name__ for cls in QualityReport.__mro__])
print(QualityReport().sections())
