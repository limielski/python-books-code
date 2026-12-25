from inspect import isfunction

events, entries = [], {}


class Field:
    def __set_name__(self, owner, name):
        events.append(("field", name))


class Base:
    def __init_subclass__(cls, *, fail=False, **kwargs):
        super().__init_subclass__(**kwargs)
        events.append(("hook", cls.__name__))
        if fail:
            raise RuntimeError("Odrzucono konfigurację")


class Meta(type):
    def __new__(mcls, name, bases, ns, *, key, fail=False):
        if type(key) is not str or not key or key in entries:
            raise ValueError("Błędny klucz")
        if not any(Base in base.__mro__ for base in bases):
            raise TypeError("Wymagana baza Base")
        if not isfunction(ns.get("report")):
            raise TypeError("Oczekiwano własnej metody")
        events.append(("new", name))
        return super().__new__(mcls, name, bases, ns, fail=fail)

    def __init__(cls, name, bases, ns, *, key, fail=False):
        super().__init__(name, bases, ns)
        events.append(("init", name))
        if key in entries:
            raise ValueError("Klucz zajęty podczas tworzenia klasy")
        entries[key] = cls


class Report(Base, metaclass=Meta, key="text"):
    column = Field()

    def report(self):
        return "OK"


assert events == [("new", "Report"), ("field", "column"), ("hook", "Report"), ("init", "Report")]
for bases, namespace, key, error in (
    ((Base,), {"column": Field()}, "absent", TypeError),
    ((Base,), {"report": Report.report}, "text", ValueError),
    ((Base,), {"report": Report.report}, "", ValueError),
    ((object,), {"report": Report.report}, "foreign", TypeError),
):
    before = events.copy()
    try:
        Meta("Rejected", bases, namespace, key=key)
    except error:
        assert events == before and entries == {"text": Report}
    else:
        raise AssertionError("Oczekiwano odmowy")

try:
    class LaterFailure(Base, metaclass=Meta, key="later", fail=True):
        column = Field()

        def report(self):
            return "OK"
except RuntimeError:
    assert events[-3:] == [("new", "LaterFailure"), ("field", "column"), ("hook", "LaterFailure")]
    assert "later" not in entries and "LaterFailure" not in globals()
else:
    raise AssertionError("Oczekiwano błędu hooka")
print(events)
