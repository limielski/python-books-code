class Station:
    def __init__(self, label, charge):
        if type(charge) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if not 0 <= charge <= 100:
            raise ValueError("Stan baterii musi być w zakresie 0–100")
        self.label = label
        self.charge = charge

    def accept_charge(self, units):
        if type(units) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if units < 0:
            raise ValueError("Dodatkowy ładunek nie może być ujemny")
        if self.charge + units > 100:
            return False
        self.charge += units
        return True

    def report(self):
        return f"{self.label}: {self.charge}"
