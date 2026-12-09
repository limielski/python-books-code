class SampleBuffer:
    def __init__(self, items=()):
        self.items = list(items)

    def __bool__(self):
        return bool(self.items)

empty = SampleBuffer()
full = SampleBuffer(["sonda"])

chosen = empty or full
print(chosen is full)  # True

result = full and "otwórz podgląd próbek"
print(result)          # otwórz podgląd próbek
