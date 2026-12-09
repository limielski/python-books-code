class Panel:
    charge: int

    def __init__(self, charge):
        self.charge = charge


panel = Panel("bardzo dużo")
print(panel.charge)  # bardzo dużo
