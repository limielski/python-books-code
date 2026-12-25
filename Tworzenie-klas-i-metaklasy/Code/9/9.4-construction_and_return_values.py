from pathlib import Path
import runpy


scope = runpy.run_path(str(Path(__file__).with_name("9.1-export_catalog.py")))
Catalog, Text = (scope[name] for name in ("Catalog", "Text"))
effects = []


class WrongConstruction(Text):
    def __new__(cls, title):
        effects.append(title)
        return object()


class WrongResult(Text):
    def report(self, rows):
        effects.extend(rows)
        return None


catalog = Catalog()
catalog.register("construction", WrongConstruction)
catalog.register("result", WrongResult)
assert effects == []
for key in ("construction", "result"):
    try:
        catalog.render(key, "A", ("12",))
    except TypeError as error:
        print(error)
    else:
        raise AssertionError("Oba wywołania powinny opisać naruszenie kontraktu")
if effects != ["A", "12"]:
    raise AssertionError("Brakuje śladu konstruktora lub metody report")
if tuple(catalog.entries) != ("construction", "result"):
    raise AssertionError("Odmowa zmieniła wpisy w katalogu")
