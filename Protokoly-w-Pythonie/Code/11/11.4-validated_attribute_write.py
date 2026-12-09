class Charge:
    def __init__(self, charge):
        self.charge = charge

    def __setattr__(self, name, value):
        if name == "charge" and value < 0:
            raise ValueError("% nie może być ujemne")
        object.__setattr__(self, name, value)

    def __delattr__(self, name):
        if name == "charge":
            raise AttributeError("Nie wolno usuwać %")
        object.__delattr__(self, name)

device = Charge(100)
device.charge = 80
print(device.charge)  # 80
