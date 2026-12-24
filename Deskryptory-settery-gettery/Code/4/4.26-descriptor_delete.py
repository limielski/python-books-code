from weakref import WeakKeyDictionary


class ProtectedStat:
    def __init__(self, default=0):
        self.default = default
        self.data = WeakKeyDictionary()

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return self.data.get(instance, self.default)

    def __set__(self, instance, value):
        if value < 0:
            raise ValueError("Stat cannot be negative!")
        self.data[instance] = value

    def __delete__(self, instance):
        # Zamiast całkowicie kasować pole, resetujemy je do wartości domyślnej!
        print("Resetuję statystykę do wartości początkowej...")
        self.data[instance] = self.default


class Panel:
    charge = ProtectedStat(default=100)

    def __init__(self, charge):
        self.charge = charge


# Użycie:
panel = Panel(45)
print(panel.charge)  # 45

del panel.charge     # Uruchamia __delete__!
print(panel.charge)  # 100 (zresetowane bezpiecznie do wartości domyślnej)
