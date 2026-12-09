class Panel:
    def __init__(self, charge, reserve, capacity):
        self.charge = charge
        self.reserve = reserve
        self.capacity = capacity

    @property
    def charge(self):
        return self._charge

    @charge.setter
    def charge(self, value):
        if value < 0:
            raise ValueError("Value cannot be negative!")
        self._charge = value

    @property
    def reserve(self):
        return self._reserve

    @reserve.setter
    def reserve(self, value):
        if value < 0:
            raise ValueError("Value cannot be negative!")
        self._reserve = value

    # Wyobraź sobie jeszcze 5 takich statystyk... 300 linijek powtarzalnego kodu!
