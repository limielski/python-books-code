from inspect import getattr_static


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
assert getattr_static(panel, "label", MISSING) is MISSING
assert getattr_static(panel, "note", MISSING) is MISSING
assert panel.effects == []
assert panel.note == "przegląd"
assert panel.label == "panel"
assert panel.effects == ["label"]

value = Value()
class Record:
    sample = value


raw = getattr_static(Record(), "sample")
assert raw is value and value.formats == 0
description = repr(raw)
assert value.formats == 1
print("Pominięta nazwa wyliczana i pole instancji; jawny repr:", description)
