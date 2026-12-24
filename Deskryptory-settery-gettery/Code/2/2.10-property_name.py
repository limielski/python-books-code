class Thermometer:
    @property
    def celsius(self):
        return 20


p = vars(Thermometer)["celsius"]
if p.__name__ != "celsius":
    raise RuntimeError("Niewłaściwa nazwa początkowa")
p.__name__ = "temperature"
value = Thermometer().celsius
if p.__name__ != "temperature" or value != 20:
    raise RuntimeError("Niepoprawna nazwa lub temperatura")
if "temperature" in vars(Thermometer):
    raise RuntimeError("Zmienił się klucz w klasie")
print("OK")
