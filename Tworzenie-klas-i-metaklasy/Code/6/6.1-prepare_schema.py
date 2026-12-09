events = []
namespaces = []


class Namespace(dict):
    def __setitem__(self, key, value):
        if key in {"code", "columns"}:
            events.append(("write", key, value))
        super().__setitem__(key, value)


class Meta(type):
    @classmethod
    def __prepare__(mcls, name, bases):
        events.append(("prepare", name))
        result = Namespace(prefix="LAB")
        namespaces.append(result)
        return result

    def __new__(mcls, name, bases, namespace):
        events.append(("new", name))
        return super().__new__(mcls, name, bases, dict(namespace))


class Plain(metaclass=Meta):
    code = prefix + "-TXT"
    columns = ("reading",)


class Table(metaclass=Meta):
    code = prefix + "-CSV"
    columns = ("reading", "unit")


assert namespaces[0] is not namespaces[1]
assert events[:4] == [
    ("prepare", "Plain"), ("write", "code", "LAB-TXT"),
    ("write", "columns", ("reading",)), ("new", "Plain"),
]
assert events[4:] == [
    ("prepare", "Table"), ("write", "code", "LAB-CSV"),
    ("write", "columns", ("reading", "unit")), ("new", "Table"),
]
namespaces[0]["code"] = "stary słownik"
assert Plain.code == "LAB-TXT"
assert Table.columns == ("reading", "unit")
print(events[:4])
