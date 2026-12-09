events = []


def build():
    class Report:
        events.append("ciało klasy")
        unit = "V"

        def __init__(self):
            self.samples = []

        def label(self):
            return f"{self.unit}: {len(self.samples)}"

    return Report


Report = build()
first, second = Report(), Report()
first.samples.append(12)
assert events == ["ciało klasy"]
assert type(first) is type(second) is Report
assert type(Report) is type and type(type) is type
assert first is not second and first is not Report
assert second.samples == []
assert Report.__module__ == __name__
assert Report.__qualname__.endswith("build.<locals>.Report")
print(first.label(), second.label(), type(Report).__name__)
