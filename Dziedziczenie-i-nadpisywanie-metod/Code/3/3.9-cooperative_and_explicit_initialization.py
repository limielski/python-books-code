class Meter:
    def __init__(self, label):
        self.label = label
        self.trace = ["Meter"]


class PoweredMeter(Meter):
    def __init__(self, label):
        super().__init__(label)
        self.charge = 100
        self.trace.append("PoweredMeter")


class TemperatureMeter(PoweredMeter):
    def __init__(self, label):
        super().__init__(label)
        self.trace.append("TemperatureMeter")


class FixedBaseMeter(PoweredMeter):
    def __init__(self, label):
        Meter.__init__(self, label)
        self.trace.append("FixedBaseMeter")


cooperative = TemperatureMeter("T-01")
fixed = FixedBaseMeter("T-02")
print(cooperative.trace, cooperative.charge)
print(fixed.trace, hasattr(fixed, "charge"))
