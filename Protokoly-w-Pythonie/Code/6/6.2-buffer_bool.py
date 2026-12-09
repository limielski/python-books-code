class SampleBuffer:
    def __init__(self, items=()):
        self.items = list(items)

    def __bool__(self):
        return bool(self.items)

empty = SampleBuffer()
full = SampleBuffer(["czujnik", "miernik"])
print(bool(empty))  # False
print(bool(full))   # True
print("Można przetwarzać" if full else "Najpierw dodaj próbkę")
