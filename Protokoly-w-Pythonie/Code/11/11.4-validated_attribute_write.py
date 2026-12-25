class Charge:
    def __init__(self, charge):
        self.charge = charge

    def __setattr__(self, name, value):
        if name == "charge" and not 0 <= value <= 100:
            raise ValueError("Naładowanie poza zakresem 0–100")
        object.__setattr__(self, name, value)

    def __delattr__(self, name):
        if name == "charge":
            raise AttributeError("Nie wolno usuwać pola charge")
        object.__delattr__(self, name)

device = Charge(100)
device.charge = 80
print(device.charge)  # 80
