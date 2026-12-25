class CycleCount:
    def __init__(self, count):
        self.count = count

    def __int__(self):
        return int(self.count)

    def __float__(self):
        return float(self.count)

cycles = CycleCount(120)
print(int(cycles))    # 120
print(float(cycles))  # 120.0
