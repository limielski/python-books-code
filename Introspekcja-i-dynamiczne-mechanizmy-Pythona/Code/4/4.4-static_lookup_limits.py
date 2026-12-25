from inspect import getattr_static


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 4.4")


class Panel:
    def __init__(self):
        self.note = "przegląd"
        self.effects = []

    @property
    def __dict__(self):
        self.effects.append("__dict__")
        return {}

    def __getattr__(self, name):
        if name == "label":
            self.effects.append("label")
            return "panel"
        raise AttributeError(name)


class Value:
    def __init__(self):
        self.formats = 0

    def __repr__(self):
        self.formats += 1
        return "<wartość>"


panel = Panel()
MISSING = object()
check(getattr_static(panel, "label", MISSING) is MISSING)
check(getattr_static(panel, "note", MISSING) is MISSING)
check(panel.effects == [])
check(panel.note == "przegląd")
check(panel.label == "panel")
check(panel.effects == ["label"])

value = Value()
class Record:
    sample = value


raw = getattr_static(Record(), "sample")
check(raw is value and value.formats == 0)
description = repr(raw)
check(value.formats == 1)
print("Pominięta nazwa wyliczana i pole instancji; jawny repr:", description)
