class Panel:
    def __init__(self, charge):
        self.charge = charge

    @staticmethod
    def is_powered(charge):
        return charge > 0


panel = Panel(30)
print(Panel.is_powered(panel.charge))  # True
