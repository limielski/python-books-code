class RangeValidator:
    def __init__(self, minimum, maximum):
        self.minimum = minimum
        self.maximum = maximum

validator = RangeValidator(0, 100)
try:
    validator(80)
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
