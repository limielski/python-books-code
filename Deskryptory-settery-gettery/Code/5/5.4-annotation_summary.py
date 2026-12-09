class Panel:
    charge: int

    def __init__(self, charge):
        self.charge = charge


panel = Panel("dużo")
print(panel.charge)  # dużo
