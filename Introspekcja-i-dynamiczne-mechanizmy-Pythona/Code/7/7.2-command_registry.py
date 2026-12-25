from inspect import signature


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 7.2")


class CommandRegistry:
    def __init__(self):
        self._entries = {}

    def register(self, name, action):
        if type(name) is not str or not name:
            raise ValueError("Polecenie wymaga niepustej nazwy tekstowej")
        if name in self._entries:
            raise ValueError(f"Nazwa jest zajęta: {name}")
        if not callable(action):
            raise TypeError("Oczekiwano obiektu wywoływalnego")
        shape = signature(action, eval_str=False)
        self._entries[name] = action, shape

    def names(self):
        return tuple(sorted(self._entries))

    def parameters(self, name):
        _, shape = self._entries[name]
        return tuple(shape.parameters)

    def invoke(self, name, /, *args, **kwargs):
        action, shape = self._entries[name]
        bound = shape.bind(*args, **kwargs)
        return action(*bound.args, **bound.kwargs)


class Meter:
    def __init__(self):
        self.entries = 0
        self.reads = 0

    @property
    def reading(self):
        self.reads += 1
        return 12

    def report(self, unit="V", *, precision=1):
        self.entries += 1
        if type(precision) is not int or precision < 0:
            raise TypeError("Precyzja wymaga nieujemnej liczby całkowitej")
        return f"{self.reading:.{precision}f} {unit}"


if __name__ == "__main__":
    meter = Meter()
    registry = CommandRegistry()
    registry.register("show", meter.report)
    registry.register("ping", lambda: "gotowe")
    check(registry.names() == ("ping", "show"))
    check(registry.parameters("show") == ("unit", "precision"))
    check(meter.entries == meter.reads == 0)
    report = registry.invoke("show", precision=0)
    check(report == "12 V" and meter.entries == meter.reads == 1)
    print(registry.names(), registry.parameters("show"), report)
