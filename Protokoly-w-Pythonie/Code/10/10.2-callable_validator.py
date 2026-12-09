class RangeValidator:
    def __init__(self, minimum, maximum):
        self.minimum = minimum
        self.maximum = maximum

    def __call__(self, value):
        if not self.minimum <= value <= self.maximum:
            raise ValueError(f"Oczekiwano {self.minimum}..{self.maximum}")
        return value

charge = RangeValidator(0, 100)
print(charge(80))  # 80
print(callable(charge))  # True
