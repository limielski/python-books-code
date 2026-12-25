class Parent:
    def label(self):
        return "baza"


seen = []


class Copying(type):
    def __new__(mcls, name, bases, namespace):
        seen.append("__classcell__" in namespace)
        return super().__new__(mcls, name, bases, dict(namespace))


class Child(Parent, metaclass=Copying):
    def label(self):
        return super().label() + " rozszerzona"


assert seen == [True]
label = Child().label()
assert label == "baza rozszerzona"


class Dropping(type):
    def __new__(mcls, name, bases, namespace):
        copied = dict(namespace)
        copied.pop("__classcell__", None)
        return super().__new__(mcls, name, bases, copied)


try:
    class Broken(Parent, metaclass=Dropping):
        def label(self):
            return super().label()
except RuntimeError:
    print("Odrzucenie po utracie komórki klasy")
else:
    raise AssertionError("CPython powinien zgłosić utratę komórki")
print(label)
