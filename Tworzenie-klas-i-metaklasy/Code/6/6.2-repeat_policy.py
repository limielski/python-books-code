events = []


class Once(dict):
    def __setitem__(self, name, value):
        if name == "code" and name in self:
            raise TypeError("Powtórzony kod eksportera")
        super().__setitem__(name, value)


class Meta(type):
    @classmethod
    def __prepare__(mcls, name, bases):
        return Once()

    def __new__(mcls, name, bases, namespace):
        events.append(name)
        return super().__new__(mcls, name, bases, namespace)


try:
    class Broken(metaclass=Meta):
        code = "A"
        code = "B"
        events.append("dalsza część ciała")
except TypeError:
    assert not events and "Broken" not in globals()
else:
    raise AssertionError("Powtórzenie nie zostało wykryte")


class Good(metaclass=Meta):
    code = "A"

    @property
    def unit(self):
        return self._unit

    @unit.setter
    def unit(self, value):
        self._unit = value


Good.code = "B"
g = Good()
g.unit = "V"
if Good.code != "B" or g.unit != "V" or events != ["Good"]:
    raise AssertionError("Nieoczekiwany stan po zmianie klasy")
print("Odmowa w ciele i zwykła późniejsza zmiana")
