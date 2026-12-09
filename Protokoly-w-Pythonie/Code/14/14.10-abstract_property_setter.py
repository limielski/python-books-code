from abc import ABC, abstractmethod

class Charge(ABC):
    @property
    @abstractmethod
    def charge(self):
        pass

    @charge.setter
    @abstractmethod
    def charge(self, value):
        pass

class ChargeReading(Charge):
    def __init__(self, charge):
        self.charge = charge

    @property
    def charge(self):
        return self._hp

    @charge.setter
    def charge(self, value):
        if value < 0:
            raise ValueError("% nie może być ujemne")
        self._hp = value

device = ChargeReading(80)
device.charge = 65
print(device.charge)  # 65
