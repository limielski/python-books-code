from inspect import isfunction


def family():
    events, entries = [], {}

    class Meta(type):
        def __new__(mcls, name, bases, namespace, *, key=None, **kwargs):
            if key is not None:
                if type(key) is not str or not key or key in entries:
                    raise ValueError("Niepoprawny albo zajęty klucz")
                if not isfunction(namespace.get("report")):
                    raise TypeError("Brak report")
            events.append(("new", name))
            return super().__new__(mcls, name, bases, namespace, **kwargs)

        def __init__(cls, name, bases, namespace, *, key=None, **kwargs):
            super().__init__(name, bases, namespace, **kwargs)
            events.append(("init", name))
            if key is not None:
                if key in entries:
                    raise ValueError("Klucz zajęty podczas tworzenia klasy")
                entries[key] = cls

    return Meta, entries, events


Meta, entries, events = family()
OtherMeta, other_entries, _ = family()


class Text(metaclass=Meta, key="text"):
    def report(self):
        return "raport"


class OtherReport(metaclass=OtherMeta, key="text"):
    def report(self):
        return "raport drugiej rodziny"


instance = Text()
report = instance.report()
assert type(Text) is Meta and type(instance) is Text
assert issubclass(Meta, type) and not issubclass(Text, Meta)
assert entries == {"text": Text} and other_entries == {"text": OtherReport}
assert Meta is not OtherMeta
assert report == "raport"
assert events == [("new", "Text"), ("init", "Text")]
print(events, tuple(entries))
