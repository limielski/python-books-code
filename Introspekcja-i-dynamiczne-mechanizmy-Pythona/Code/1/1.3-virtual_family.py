from abc import ABC, abstractmethod


class ReportSource(ABC):
    @abstractmethod
    def report(self):
        """Zwróć raport."""


class LegacyBox:
    pass


ReportSource.register(LegacyBox)
box = LegacyBox()
assert isinstance(box, ReportSource)
assert issubclass(LegacyBox, ReportSource)
assert ReportSource not in LegacyBox.__mro__
assert not hasattr(box, "report")
print("Wirtualna podklasa, bez odziedziczonej metody")


class LabelPolicy(type):
    def __instancecheck__(cls, candidate):
        return type(candidate) is str and candidate.startswith("LAB-")


class LabLabel(metaclass=LabelPolicy):
    pass


assert isinstance("LAB-17", LabLabel)
assert not isinstance("EXT-17", LabLabel)
assert type("LAB-17") is str
assert not issubclass(str, LabLabel)
print("Rozpoznano etykietę LAB-17 według własnej reguły")
