class Odczyt:
    def __init__(self, czujnik, mv):
        self.czujnik = czujnik
        self.mv = mv


odczyt = Odczyt("A1", 42)
print(odczyt)
print(odczyt.czujnik, odczyt.mv, "mV")
