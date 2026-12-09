class Panel:
    def __init__(self, charge):
        self.charge = charge

    def recharge(self, points):
        self.charge += points
        return self.charge


panel = Panel(40)

print(panel.recharge(5))          # 45
print(Panel.recharge(panel, 5))  # 50
