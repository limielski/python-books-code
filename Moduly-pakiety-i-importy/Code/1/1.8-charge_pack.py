class ChargePack:
    def __init__(self, units):
        if type(units) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if units <= 0:
            raise ValueError("Ładunek wkładu musi być dodatni")
        self.units = units
        self.used = False

    def use_on(self, station):
        if self.used or not station.accept_charge(self.units):
            return False
        self.used = True
        return True
