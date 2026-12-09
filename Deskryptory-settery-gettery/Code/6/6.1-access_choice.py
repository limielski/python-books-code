"""Tom 15 — studium D01: atrybut, property, metoda i deskryptor.

Reguła zakresu dotyczy pojedynczego pola lub jest współdzielona.
"""


class Note:
    """Zwykły, jawny atrybut — bez potrzeby walidacji."""

    def __init__(self, text):
        self.text = text


def percent_value(value, message):
    if type(value) is not int or not 0 <= value <= 100:
        raise ValueError(message)
    return value


class ChargeLimit:
    """Jedno kontrolowane pole o zachowanej składni dostępu."""

    def __init__(self, charge):
        self.charge = charge

    @property
    def charge(self):
        return self._charge

    @charge.setter
    def charge(self, value):
        self._charge = percent_value(value, "Poziom naładowania musi mieścić się w 0–100")


class InRange:
    """Jedna reguła używana przez kilka pól różnych instancji."""

    def __set_name__(self, owner, name):
        self.storage_name = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        return getattr(instance, self.storage_name)

    def __set__(self, instance, value):
        setattr(instance, self.storage_name, percent_value(value, "Wartość musi mieścić się w 0–100"))


class Status:
    charge = InRange()
    reserve = InRange()

    def __init__(self, charge, reserve):
        self.charge = charge
        self.reserve = reserve



class PropertyStatus(ChargeLimit):
    def __init__(self, charge, reserve):
        super().__init__(charge)
        self.reserve = reserve

    @property
    def reserve(self):
        return self._reserve

    @reserve.setter
    def reserve(self, value):
        self._reserve = percent_value(value, "Wartość musi mieścić się w 0–100")


class ReadingStatus:
    def __init__(self, value):
        self._charge = ChargeLimit(value)

    @property
    def charge(self):
        return self._charge.charge

    def refresh(self, read):
        self._charge.charge = read()

def demonstrate():
    note = Note("Przegląd panelu")
    note.text = "Kontrola zakończona"
    print("Atrybut:", note.text)

    ada = ChargeLimit(70)
    ada.charge = 60
    print("Property:", ada.charge)
    try:
        ada.charge = -5
    except ValueError as error:
        print("Odrzucono:", error)

    status = Status(80, 40)
    other = Status(15, 95)
    status.reserve = 25
    print("Deskryptor:", status.charge, status.reserve)
    print("Drugi obiekt:", other.charge, other.reserve)
    station = ReadingStatus(15)
    station.refresh(lambda: 20)
    print("Ostatni odczyt:", station.charge)


if __name__ == "__main__":
    demonstrate()
