from abc import abstractmethod
from pathlib import Path
import runpy


scope = runpy.run_path(str(Path(__file__).with_name("9.1-export_catalog.py")))
Catalog, Exporter, Text = (scope[name] for name in ("Catalog", "Exporter", "Text"))


class Abstract(Exporter):
    @abstractmethod
    def report(self, rows):
        raise NotImplementedError


class Missing(Exporter):
    pass


class Descriptor(Exporter):
    @property
    def report(self):
        raise AssertionError("Walidator nie powinien uruchomić gettera")


class BadShape(Exporter):
    def report(self, rows, decimals):
        return "wynik"


class WrongInit(Exporter):
    def __init__(self):
        pass

    def report(self, rows):
        return "wynik"


class NoSignature(Text):
    __signature__ = "błędny opis"


catalog = Catalog()
catalog.register("text", Text)
for key, model, error in (
    ("", Missing, ValueError), ("text", Missing, ValueError),
    ("alias", Text, ValueError), ("base", Exporter, TypeError),
    ("instance", Text("X"), TypeError), ("foreign", object, TypeError),
    ("abstract", Abstract, TypeError), ("missing", Missing, TypeError),
    ("property", Descriptor, TypeError), ("shape", BadShape, TypeError),
    ("init", WrongInit, TypeError), ("signature", NoSignature, TypeError),
):
    try:
        catalog.register(key, model)
    except error:
        if dict(catalog.entries) != {"text": Text}:
            raise AssertionError("Odmowa zmieniła katalog")
    else:
        raise AssertionError(f"Powinno odrzucić {key}")
print("12 odmów, zachowany wpis i działanie:", catalog.render("text", "A", ("12",)))
