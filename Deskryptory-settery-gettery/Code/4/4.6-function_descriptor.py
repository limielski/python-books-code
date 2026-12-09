class Panel:
    def __init__(self, charge):
        self.charge = charge

    def recharge(self, amount):
        self.charge += amount


panel = Panel(50)

# 1. Dostęp przez klasę (instance is None) -> dostajemy zwykłą funkcję:
print(Panel.recharge)
# Wynik: <function Panel.recharge at 0x...>

# 2. Dostęp przez obiekt (instance = panel) -> uruchamia się __get__ funkcji!
print(panel.recharge)
# Wynik: <bound method Panel.recharge of <__main__.Panel object at 0x...>>
