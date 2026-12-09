class PowerPanel:
    def __init__(self, charge):
        self.charge = charge

    @property
    def charge(self):
        return self._charge

    @charge.setter
    def charge(self, value):
        if type(value) is not int:
            raise TypeError("naładowanie wymaga int")
        if not 0 <= value <= 100:
            raise ValueError("naładowanie musi należeć do 0–100")
        self._charge = value

    @property
    def ready(self):
        return self.charge >= 30


class RecordingPanel(PowerPanel):
    def __init__(self, charge):
        self.history = []
        super().__init__(charge)

    @PowerPanel.charge.setter
    def charge(self, value):
        PowerPanel.charge.fset(self, value)
        self.history.append(self.charge)


def main():
    a, b = RecordingPanel(29), PowerPanel(100)
    assert not a.ready
    a.charge = 30
    try:
        a.charge = 120
    except ValueError:
        pass
    assert a.ready and a.history == [29, 30]
    assert b.charge == 100
    print(a.charge, a.ready, a.history, b.charge)


if __name__ == "__main__":
    main()
