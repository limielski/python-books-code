events = []


class Field:
    def __set_name__(self, owner, name):
        events.append(("field", name))


class Base:
    def __init_subclass__(cls):
        events.append(("subclass", cls.__name__))


def reject(cls):
    events.append(("decorator", cls.__name__))
    raise TypeError("Niepoprawna deklaracja")


class RejectBefore(type):
    def __new__(mcls, name, bases, namespace):
        events.append(("metaclass", name))
        raise TypeError("Niepoprawna deklaracja")


try:
    @reject
    class Late(Base):
        events.append(("body", "Late"))
        code = Field()
except TypeError:
    assert events == [("body", "Late"), ("field", "code"),
                      ("subclass", "Late"), ("decorator", "Late")]
    assert "Late" not in globals()
else:
    raise AssertionError("Oczekiwano błędu dekoratora")

try:
    class Early(Base, metaclass=RejectBefore):
        events.append(("body", "Early"))
        code = Field()
except TypeError:
    assert events[-2:] == [("body", "Early"), ("metaclass", "Early")]
    assert "Early" not in globals()
else:
    raise AssertionError("Oczekiwano błędu metaklasy")
print(events)
