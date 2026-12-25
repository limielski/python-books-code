events = []


class Exporter:
    def __init_subclass__(cls, *, format_name, **kwargs):
        super().__init_subclass__(**kwargs)
        cls.format_name = format_name
        events.append(cls.__name__)


class Plain(Exporter, format_name="text"):
    pass


assert events == ["Plain"]
first, second = Plain(), Plain()
assert first.format_name == second.format_name == "text"
assert events == ["Plain"]
assert type(Plain) is type
print(events, Plain.format_name)
