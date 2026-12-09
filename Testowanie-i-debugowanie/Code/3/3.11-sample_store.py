from dataclasses import dataclass


@dataclass(frozen=True)
class Sample:
    name: str
    amount: int


class Station:
    def __init__(self, level=100):
        if type(level) is not int:
            raise TypeError("Poziom musi być liczbą całkowitą")
        if not 0 <= level <= 100:
            raise ValueError("Poziom poza zakresem 0–100")
        self.level = level
        self.samples = []
        self.ready = False

    def calibrate(self):
        self.ready = True

    def adjust(self, delta):
        if type(delta) is not int:
            raise TypeError("Korekta musi być liczbą całkowitą")
        self.level = min(100, max(0, self.level + delta))

    def replenish(self, amount):
        if type(amount) is not int:
            raise TypeError("Ilość musi być liczbą całkowitą")
        if amount < 0:
            raise ValueError("Ilość nie może być ujemna")
        self.adjust(amount)

    def store(self, sample):
        if any(existing.name == sample.name for existing in self.samples):
            return False
        self.samples.append(sample)
        return True

    def apply(self, sample):
        for index, owned in enumerate(self.samples):
            if owned is sample:
                self.adjust(owned.amount)
                del self.samples[index]
                return
        raise ValueError("Obca próbka")
