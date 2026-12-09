class Panel:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def recharge(self, points):
        self.charge += points
        return self.charge


panel = Panel("Panel A", 40)
print(panel.recharge(15))  # 55
