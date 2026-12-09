class MeasuringPoint:
    def __init__(self, *, label, **options):
        super().__init__(**options)
        self.label = label


class WithTolerance:
    def __init__(self, *, tolerance, **options):
        super().__init__(**options)
        self.tolerance = tolerance


class WithHistory:
    def __init__(self, **options):
        super().__init__(**options)
        self.history = []


class QualityPoint(WithTolerance, WithHistory, MeasuringPoint):
    pass


first = QualityPoint(label="T-01", tolerance=0.2)
second = QualityPoint(label="T-02", tolerance=0.5)
first.history.append(21.3)
print(first.label, first.tolerance, first.history)
print(second.label, second.tolerance, second.history)

try:
    QualityPoint(label="T-03", tolerance=0.3, extra=True)
except TypeError as error:
    print("Niewykorzystany argument:", type(error).__name__)
