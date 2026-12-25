from pathlib import Path
import runpy


scope = runpy.run_path(str(Path(__file__).with_name("9.1-export_catalog.py")))
Catalog, Exporter, Text = (scope[name] for name in ("Catalog", "Exporter", "Text"))
constructed = []


class CountingText(Text):
    def __init__(self, title):
        super().__init__(title)
        constructed.append(title)


class Lines(Exporter):
    def report(self, rows):
        return "\n".join((self.title, *rows))


catalog, independent = Catalog(), Catalog()
view = catalog.entries
catalog.register("text", CountingText)
catalog.register("lines", Lines)
if view != {"text": CountingText, "lines": Lines} or independent.entries:
    raise AssertionError("Katalogi powinny mieć własne wpisy")
if constructed:
    raise AssertionError("Rejestracja nie powinna tworzyć eksportera")
try:
    view["other"] = Lines
except TypeError:
    pass
else:
    raise AssertionError("Widok katalogu ma być tylko do odczytu")

first = catalog.create("text", "A")
second = catalog.create("text", "B")
if type(first) is not CountingText or type(second) is not CountingText:
    raise AssertionError("Nieoczekiwany typ eksportera")
if first is second or first.rows_seen is second.rows_seen:
    raise AssertionError("Eksportery współdzielą stan")
left = first.report(("12", "13"))
if second.rows_seen:
    raise AssertionError("Wiersze A trafiły do B")
right = second.report(("14",))
lines = catalog.render("lines", "A", ("12", "13"))
if (left, right, lines) != ("A: 12, 13", "B: 14", "A\n12\n13"):
    raise AssertionError("Błędna treść raportu")
if constructed != ["A", "B"]:
    raise AssertionError("Oczekiwano dokładnie dwóch wywołań CountingText")
print(tuple(view), "dwa niezależne eksportery oraz dwa kontrakty wyników")
