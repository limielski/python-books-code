class Meter:
    def __init__(self, label, charge):
        if type(charge) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if not 0 <= charge <= 100:
            raise ValueError("Poziom baterii musi należeć do zakresu 0–100")
        self.label = label
        self._charge = charge

    def charge(self):
        return self._charge

    def drain(self, requested):
        if type(requested) is not int:
            raise TypeError("Oczekiwano liczby całkowitej")
        if requested < 0:
            raise ValueError("Żądanie nie może być ujemne")
        removed = min(requested, self._charge)
        self._charge -= removed
        return removed


meter = Meter("M-01", 30)
print(meter.drain(50), meter.charge())
try:
    meter.drain(-1)
except ValueError as error:
    print(type(error).__name__, meter.charge())
