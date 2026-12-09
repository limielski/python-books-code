import runpy
from pathlib import Path


Code = runpy.run_path(str(Path(__file__).with_name("4.1-field_binding.py")),
                      run_name="fields")["Code"]
trail = []


class TracedCode(Code):
    def __set_name__(self, owner, name):
        super().__set_name__(owner, name)
        trail.append(("field", name))


class Base:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        trail.append(("subclass", cls.code.binding[1]))


class Gauge(Base):
    code = TracedCode()


assert trail == [("field", "code"), ("subclass", "code")]
late = TracedCode()
Gauge.zone = late
assert not hasattr(late, "binding")
late.__set_name__(Gauge, "zone")
gauge = Gauge()
gauge.code, gauge.zone = "M", "L"
assert vars(gauge) == {"_code": "M", "_zone": "L"}
assert trail == [("field", "code"), ("subclass", "code"), ("field", "zone")]
print(trail)
