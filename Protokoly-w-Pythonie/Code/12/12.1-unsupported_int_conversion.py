class CycleCount:
    def __init__(self, count):
        self.count = count

cycles = CycleCount(120)
try:
    print(int(cycles))
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
