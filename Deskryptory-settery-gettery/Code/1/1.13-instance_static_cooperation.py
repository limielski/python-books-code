class Panel:
    def __init__(self, charge):
        self.charge = charge

    @staticmethod
    def valid_charge(value):
        return isinstance(value, int) and value >= 0

    def set_charge(self, value):
        if not self.valid_charge(value):
            raise ValueError("Niepoprawny poziom naładowania")
        self.charge = value


panel = Panel(50)
panel.set_charge(80)
print(panel.charge)  # 80
