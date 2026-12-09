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
assert view == {"text": CountingText, "lines": Lines} and independent.entries == {}
assert constructed == []
try:
    view["other"] = Lines
except TypeError:
    pass
else:
    raise AssertionError("Widok katalogu ma być tylko do odczytu")

first = catalog.create("text", "A")
second = catalog.create("text", "B")
assert type(first) is type(second) is CountingText and first is not second
assert first.rows_seen is not second.rows_seen
assert first.report(("12", "13")) == "A: 12, 13"
assert second.rows_seen == []
assert second.report(("14",)) == "B: 14"
assert catalog.render("lines", "A", ("12", "13")) == "A\n12\n13"
assert constructed == ["A", "B"]
print(tuple(view), "dwa niezależne eksportery oraz dwa kontrakty wyników")
