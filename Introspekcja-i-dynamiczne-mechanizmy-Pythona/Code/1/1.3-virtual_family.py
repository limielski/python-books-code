from abc import ABC, abstractmethod


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 1.3")


class ReportSource(ABC):
    @abstractmethod
    def report(self):
        """Zwróć raport."""


class LegacyBox:
    pass


ReportSource.register(LegacyBox)
box = LegacyBox()
check(isinstance(box, ReportSource))
check(issubclass(LegacyBox, ReportSource))
check(ReportSource not in LegacyBox.__mro__)
check(not hasattr(box, "report"))
print("Wirtualna podklasa, bez odziedziczonej metody")


class LabelPolicy(type):
    def __instancecheck__(cls, candidate):
        return type(candidate) is str and candidate.startswith("LAB-")


class LabLabel(metaclass=LabelPolicy):
    pass


check(isinstance("LAB-17", LabLabel))
check(not isinstance("EXT-17", LabLabel))
check(type("LAB-17") is str)
check(not issubclass(str, LabLabel))
print("Rozpoznano etykietę LAB-17 według własnej reguły")
