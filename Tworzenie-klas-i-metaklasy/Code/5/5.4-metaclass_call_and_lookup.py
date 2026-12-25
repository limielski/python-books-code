events = []


class Meta(type):
    @property
    def format_name(cls):
        return cls.__name__.lower()

    def __call__(cls, *args, **kwargs):
        events.append("wywołanie klasy")
        return super().__call__(*args, **kwargs)


class Report(metaclass=Meta):
    def __init__(self):
        events.append("inicjalizacja instancji")

    def __call__(self):
        events.append("wywołanie instancji")


r = Report()
r()
assert events == ["wywołanie klasy", "inicjalizacja instancji", "wywołanie instancji"]
name = Report.format_name
visible = hasattr(r, "format_name")
assert name == "report" and not visible
assert "format_name" in vars(Meta) and "format_name" not in vars(Report)
print(events, name)
