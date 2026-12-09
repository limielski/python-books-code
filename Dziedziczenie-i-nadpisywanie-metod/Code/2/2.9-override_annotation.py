from typing import override


class Meter:
    def report(self) -> str:
        return "Raport ogólny"


class TemperatureMeter(Meter):
    @override
    def report(self) -> str:
        return "Raport temperatury"


class MisspelledMeter(Meter):
    @override
    def repport(self) -> str:
        return "Metoda pod inną nazwą"


print(TemperatureMeter().report())
print(MisspelledMeter().report())
