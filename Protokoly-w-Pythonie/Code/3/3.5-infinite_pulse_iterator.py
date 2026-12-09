class PulseIterator:
    def __init__(self, step=50):
        self.step = step
        self.number = 0

    def __iter__(self):
        return self

    def __next__(self):
        self.number += 1
        return self.number * self.step


pulses = PulseIterator()
print(next(pulses))  # 50
print(next(pulses))  # 100
print(next(pulses))  # 150
