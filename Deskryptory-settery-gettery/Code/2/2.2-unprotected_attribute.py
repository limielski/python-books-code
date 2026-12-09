class Panel:
    def __init__(self, charge):
        self.charge = charge


# Użycie:
panel = Panel(100)

panel.charge = -500  # Tego nie chcemy!
print(panel.charge)   # -500
