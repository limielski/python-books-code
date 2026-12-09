class Panel:
    def __init__(self, charge):
        self.charge = charge

    def __getattribute__(self, name):
        print("Szukam atrybutu:", name)
        return super().__getattribute__(name)


panel = Panel(100)
print(panel.charge)
# Szukam atrybutu: charge
# 100
