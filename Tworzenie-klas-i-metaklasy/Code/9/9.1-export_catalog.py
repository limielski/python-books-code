import sys
from abc import ABC
from inspect import getattr_static, isabstract, isfunction, signature
from types import MappingProxyType


def call_signature(target):
    if sys.version_info >= (3, 14):
        from annotationlib import Format

        return signature(target, annotation_format=Format.STRING)
    return signature(target, eval_str=False)


class Exporter(ABC):
    def __init__(self, title):
        self.title = title
        self.rows_seen = []


class Catalog:
    def __init__(self):
        self._entries = {}

    @property
    def entries(self):
        return MappingProxyType(self._entries)

    def register(self, key, cls):
        if type(key) is not str or not key or key.strip() != key:
            raise ValueError("Wymagana niepusta nazwa bez brzegowych spacji")
        if key in self._entries:
            raise ValueError("Klucz jest zajęty")
        if not issubclass(type(cls), type) or cls is Exporter or not any(
            base is Exporter for base in cls.__mro__
        ):
            raise TypeError("Wymagana klasa pochodna Exporter")
        if isabstract(cls):
            raise TypeError("Klasa abstrakcyjna")
        if any(known is cls for known in self._entries.values()):
            raise ValueError("Klasa jest już zarejestrowana")
        method = getattr_static(cls, "report", None)
        if not isfunction(method):
            raise TypeError("Wymagana zwykła metoda report")
        try:
            call_signature(method).bind(object(), ("wiersz",))
            call_signature(cls).bind("tytuł")
        except (TypeError, ValueError) as error:
            raise TypeError("Niezgodna lub niedostępna sygnatura") from error
        self._entries[key] = cls

    def create(self, key, title):
        cls = self._entries[key]
        instance = cls(title)
        if type(instance) is not cls:
            raise TypeError("Konstruktor zwrócił obcy typ")
        return instance

    def render(self, key, title, rows):
        result = self.create(key, title).report(rows)
        if not isinstance(result, str):
            raise TypeError("Raport powinien być tekstem")
        return result


class Text(Exporter):
    def report(self, rows):
        self.rows_seen.extend(rows)
        return f"{self.title}: {', '.join(self.rows_seen)}"


if __name__ == "__main__":
    catalog = Catalog()
    catalog.register("text", Text)
    print(catalog.render("text", "Pomiary", ("A", "B")))
