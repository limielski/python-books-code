from dataclasses import KW_ONLY, dataclass, field, fields
from inspect import Parameter, signature
from typing import ClassVar


@dataclass
class Request:
    code: str
    priority: int = 2


@dataclass
class ScheduledRequest(Request):
    schema: ClassVar[int] = 1
    _: KW_ONLY
    site: str
    note: str = field(default="", repr=False, compare=False)
    status: str = field(default="new", init=False)


entry = ScheduledRequest("A", site="Poznań", note="wewnętrzna")
assert [f.name for f in fields(entry)] == [
    "code", "priority", "site", "note", "status",
]
assert list(signature(ScheduledRequest).parameters) == [
    "code", "priority", "site", "note",
]
assert signature(ScheduledRequest).parameters["site"].kind is Parameter.KEYWORD_ONLY
assert entry == ScheduledRequest("A", site="Poznań", note="inna")
assert "note=" not in repr(entry)
assert ScheduledRequest.__match_args__ == ("code", "priority")
match entry:
    case ScheduledRequest("A", priority, site="Poznań"):
        print("Priorytet dopasowania:", priority)
    case _:
        raise AssertionError("Wzorzec powinien pasować")
try:
    @dataclass
    class InvalidRequest(Request):
        site: str
except TypeError:
    print("Wymagany parametr pozycyjny nie może następować po domyślnym")
else:
    raise AssertionError("Pozwolono na niepoprawną sygnaturę")
