from inspect import isfunction
from types import MappingProxyType


def family():
    entries = {}

    class Base:
        registry = MappingProxyType(entries)

        def __init_subclass__(cls, *, key, **kwargs):
            super().__init_subclass__(**kwargs)
            if type(key) is not str or not key:
                raise ValueError("Wymagana niepusta nazwa")
            if key in entries:
                raise ValueError("Klucz zajęty")
            if not isfunction(vars(cls).get("report")):
                raise TypeError("Wymagana własna metoda report")
            entries[key] = cls

    return Base


A, B = family(), family()
view = A.registry


class Text(A, key="text"):
    def report(self, rows):
        return " | ".join(rows)


class Other(B, key="text"):
    def report(self, rows, unit):
        return unit, rows


assert view["text"] is Text and B.registry["text"] is Other
report = Text().report(["A", "B"])
assert report == "A | B"

for key, body in (("text", {"report": Text.report}), ("absent", {})):
    try:
        type("Rejected", (A,), body, key=key)
    except (ValueError, TypeError):
        assert tuple(view) == ("text",)
    else:
        raise AssertionError("Definicja powinna być odrzucona")

try:
    type("WrongOption", (A,), {"report": Text.report}, key="typo", extra=True)
except TypeError:
    assert "typo" not in view
else:
    raise AssertionError("Nieznany argument powinien dojść do object")

try:
    view["other"] = Other
except TypeError:
    pass
else:
    raise AssertionError("Widok powinien odrzucić przypisanie")

try:
    Other().report(["A"])
except TypeError:
    print("Kontrola deklaracji przepuściła niezgodną sygnaturę")
else:
    raise AssertionError("Brakuje wymaganej jednostki")
print(tuple(view), tuple(B.registry), view["text"] is Text)
