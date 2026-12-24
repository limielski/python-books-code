class InstrumentType(type):
    @property
    def level(cls):
        return "reguła klasy"


class Instrument(metaclass=InstrumentType):
    level = 17


print(vars(Instrument)["level"])
print(Instrument.level)
print(Instrument().level)
