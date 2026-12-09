class Odczyt:
    def __init__(self, czujnik, mv):
        self.czujnik = czujnik
        self.mv = mv

    def __str__(self):
        return f"{self.czujnik}: {self.mv} mV"


pierwszy = Odczyt("A1", 42)
drugi = Odczyt("B1", 0)

print(pierwszy)
print(drugi)
print(str(pierwszy) == "A1: 42 mV", pierwszy.mv, drugi.mv)
