class Panel:
    # Tworzymy atrybuty klasy, podpinając naszego wielorazowego bramkarza:
    charge = NonNegative("charge")
    reserve = NonNegative("reserve")
    capacity = NonNegative("capacity")

    def __init__(self, charge, reserve, capacity):
        self.charge = charge
        self.reserve = reserve
        self.capacity = capacity

# Użycie:
panel = Panel(100, 50, 80)
panel.reserve -= 10
print(panel.reserve)      # 40
# panel.capacity = -5   # Rzuci ValueError: Value cannot be negative!
