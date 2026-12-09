class Panel:
    def __init__(self, name, charge):
        self.name = name
        self.charge = charge

    def recharge(self, points):
        self.charge += points


panel_a = Panel("Panel A", 40)
panel_b = Panel("Panel B", 70)

panel_a.recharge(10)
panel_b.recharge(5)

print(panel_a.charge)   # 50
print(panel_b.charge)  # 75
