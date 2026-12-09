class Calibration:
    def __init__(self, base, detail_multiplier=2):
        self.base = base
        self.detail_multiplier = detail_multiplier
        self.calls = 0

    def __call__(self, detailed=False):
        self.calls += 1
        return self.base * (self.detail_multiplier if detailed else 1)

calculate = Calibration(12)
print(calculate())               # 12
print(calculate(detailed=True))  # 24
print(calculate.calls)          # 2
