class DefaultPower:
    def __get__(self, instance, owner):
        if instance is None:
            return self
        print("Obliczam moc (kosztowna operacja)...")
        value = instance.strength * 2 + 10
        # Zapisujemy gotowy wynik bezpośrednio w słowniku obiektu 'panel'!
        instance.__dict__["power"] = value
        return value


class Panel:
    power = DefaultPower()

    def __init__(self, strength):
        self.strength = strength


# Użycie:
panel = Panel(20)
print(panel.power)  # Uruchomi __get__ i wypisze komunikat -> 50
print(panel.power)  # NIE uruchomi __get__! Od razu zwróci 50 z pamięci!
