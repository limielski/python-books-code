trace = []


class Naming:
    def __init_subclass__(cls, *, label, **kwargs):
        trace.append(("label", label))
        super().__init_subclass__(**kwargs)


class Revision:
    def __init_subclass__(cls, *, revision, **kwargs):
        trace.append(("revision", revision))
        if revision < 1:
            raise ValueError("Numer rewizji")
        super().__init_subclass__(**kwargs)


class Good(Naming, Revision, label="A", revision=1):
    pass


try:
    class Invalid(Naming, Revision, label="B", revision=0):
        pass
except ValueError:
    assert "Invalid" not in globals()
else:
    raise AssertionError("Oczekiwano odmowy")


class Stops:
    def __init_subclass__(cls, **kwargs):
        trace.append(("stop", cls.__name__))


class Silent(Stops, Revision, revision=2):
    pass


assert trace == [("label", "A"), ("revision", 1), ("label", "B"),
                 ("revision", 0), ("stop", "Silent")]
print(trace)
