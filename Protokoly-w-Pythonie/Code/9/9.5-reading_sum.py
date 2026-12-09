class CycleCount:
    def __init__(self, count):
        if count < 0:
            raise ValueError("Doświadczenie nie może być ujemne")
        self.count = count

    def __add__(self, other):
        if isinstance(other, CycleCount):
            amount = other.count
        elif isinstance(other, int):
            amount = other
        else:
            return NotImplemented
        return CycleCount(self.count + amount)

    def __radd__(self, other):
        return self.__add__(other)

cycles = CycleCount(10)
print((cycles + CycleCount(5)).count)  # 15
print((5 + cycles).count)             # 15
