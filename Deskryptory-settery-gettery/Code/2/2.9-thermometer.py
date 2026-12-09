class Thermometer:
    def __init__(self, celsius):
        self.celsius = celsius

    @property
    def celsius(self):
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        if value < -273.15:
            raise ValueError("Temperatura poniżej zera absolutnego")
        self._celsius = value

    @property
    def fahrenheit(self):
        return self.celsius * 1.8 + 32


temp = Thermometer(25)
print(temp.celsius)     # 25
print(temp.fahrenheit)  # 77.0

temp.celsius = 0
print(temp.fahrenheit)  # 32.0

# temp.celsius = -300   # Powinno rzucić ValueError!
# temp.fahrenheit = 100 # Powinno rzucić AttributeError!

