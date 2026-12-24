class BrokenNonNegative:
    def __get__(self, instance, owner):
        if instance is None:
            return self
        return self.value

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Value cannot be negative!")
        # BŁĄD KRYTYCZNY: zapisujemy w deskryptorze, a nie w instancji!
        self.value = value


class Rotor:
    __slots__ = ("speed",)
    load = BrokenNonNegative()

    def __init__(self, speed, load):
        self.speed = speed
        self.load = load


# Tworzymy dwa różne wirniki:
small_rotor = Rotor(50, 10)
large_rotor = Rotor(30, 999)

# Sprawdzamy obciążenie małego wirnika...
print(small_rotor.load)  # Wynik: 999! (Dane zostały nadpisane!)
