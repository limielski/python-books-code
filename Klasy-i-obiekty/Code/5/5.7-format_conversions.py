class Odczyt:
    def __init__(self, czujnik, mv):
        self.czujnik = czujnik
        self.mv = mv

    def __str__(self):
        return f"{self.czujnik}: {self.mv} mV"

    def __repr__(self):
        return f"Odczyt(czujnik={self.czujnik!r}, mv={self.mv!r})"


odczyt = Odczyt('czujnik "A"', 42)
print(f"{odczyt}")
print(format(odczyt, "") == str(odczyt))
print(f"{odczyt!s}")
print(f"{odczyt!r}")
print(f"|{odczyt!s:>28}|")
try:
    format(odczyt, ">28")
except TypeError as blad:
    print(type(blad).__name__)
