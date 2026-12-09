class Panel:
    def __init__(self, name, charge):
        if not self.valid_charge(charge):
            raise ValueError("Niepoprawny poziom naładowania")
        self.name = name
        self.charge = charge

    def recharge(self, points):
        if not isinstance(points, int) or points < 0:
            raise ValueError("Przyrost naładowania musi być nieujemny")
        self.charge += points
        return self.charge

    @classmethod
    def from_text(cls, text):
        name, charge = text.split(":", maxsplit=1)
        return cls(name, int(charge))

    @staticmethod
    def valid_charge(value):
        return isinstance(value, int) and value >= 0


panel = Panel.from_text("Panel A:40")
print(panel.recharge(5))           # 45
print(Panel.valid_charge(45))  # True
