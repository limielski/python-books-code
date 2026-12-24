from weakref import WeakKeyDictionary


class SafeNonNegative:
    def __init__(self):
        # Inteligentny słownik, który sam sprząta po usuniętych obiektach
        self.data = WeakKeyDictionary()

    def __get__(self, instance, owner):
        if instance is None:
            return self
        try:
            return self.data[instance]
        except KeyError:
            raise AttributeError("load") from None

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Value cannot be negative!")
        self.data[instance] = value


class Rotor:
    __slots__ = ("speed", "__weakref__")
    load = SafeNonNegative()

    def __init__(self, speed, load):
        self.speed = speed
        self.load = load


# Testowanie:
small_rotor = Rotor(50, 10)
large_rotor = Rotor(30, 999)

print(small_rotor.load)   # 10 (każdy wirnik ma własne dane!)
print(large_rotor.load)  # 999
