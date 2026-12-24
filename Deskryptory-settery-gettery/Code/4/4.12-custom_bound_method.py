class MyMethod:
    def __init__(self, func):
        self.func = func

    def __get__(self, instance, owner):
        if instance is None:
            # Zapytanie przez klasę (Panel.recharge) zwraca surową funkcję
            return self.func

        # Zapytanie przez obiekt (panel.recharge) zwraca funkcję z już podstawionym 'self'!
        def bound_method(*args, **kwargs):
            return self.func(instance, *args, **kwargs)

        return bound_method


# Zwykła funkcja napisana poza klasą:
def external_recharge(panel, amount):
    panel.charge += amount


class Panel:
    # Podpinamy funkcję przez nasz deskryptor:
    recharge = MyMethod(external_recharge)

    def __init__(self, charge):
        self.charge = charge


# Wywołanie zmienia stan panelu. Obiekt wywoływany jest funkcją.
panel = Panel(50)
panel.recharge(30)       # Python wywołuje bound_method(30) -> external_recharge(panel, 30)
print(panel.charge)  # 80
