class Panel:
    def __init__(self, charge):
        self.charge = charge

    @property
    def charge(self):
        return self._charge

    @charge.setter
    def charge(self, value):
        self._charge = value

# Użycie:
panel = Panel(100)
print(panel.charge)  # 100
panel.charge = 80
print(panel.charge)  # 80
