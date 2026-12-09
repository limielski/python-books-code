from contextlib import ExitStack
from weakref import WeakKeyDictionary


def checked_level(value):
    if type(value) is not int or not 0 <= value <= 100:
        raise ValueError("poziom poza zakresem")
    return value


class PublicRegulator:
    def __init__(self, level):
        self.set_level(level)

    def set_level(self, value):
        self.level = checked_level(value)


class Regulator(PublicRegulator):
    @property
    def level(self):
        return self._level

    @level.setter
    def level(self, value):
        self._level = checked_level(value)

    def set_level(self, value):
        self.level = value



def class_events():
    trace = []

    class Field:
        def __set_name__(self, owner, name):
            self.name = name
            trace.append(("nazwa", owner.__name__, name))

    class Registry:
        def __init_subclass__(cls, *, group, **kwargs):
            super().__init_subclass__(**kwargs)
            owned = [field.name for field in vars(cls).values() if isinstance(field, Field)]
            trace.append(("rejestr", group, owned))

    class Device(Registry, group="laboratorium"):
        reading = Field()

    return trace


class Channel:
    def __init__(self, name, trace):
        self.name = name
        self.trace = trace

    def open(self):
        self.trace.append(("otwórz", self.name))
        return self

    def close(self, *_):
        self.trace.append(("zamknij", self.name))
        return False


class PortableChannel(Channel):
    def __enter__(self):
        return self.open()

    def __exit__(self, *exc):
        return self.close(*exc)


class DescriptorChannel(Channel):
    __enter__ = property(lambda self: self.open)
    __exit__ = property(lambda self: self.close)


def diagnose(names, trace, channel_class, *, fail=False):
    with ExitStack() as stack:
        channels = [stack.enter_context(channel_class(name, trace)) for name in names]
        if fail:
            raise ValueError("błąd odczytu")
        return [channel.name for channel in channels]


def equal_keys():
    from dataclasses import dataclass

    @dataclass(frozen=True)
    class DeviceId:
        name: str

    first, second = DeviceId("A"), DeviceId("A")
    assert first is not second and first == second
    values = WeakKeyDictionary()
    values[first] = 10
    values[second] = 20
    # Podmiana wartości nie podmieniła pierwotnego klucza.
    return values, first, second


def main():
    loose, strict = PublicRegulator(40), Regulator(40)
    loose.level = -1
    try:
        strict.level = -1
    except ValueError:
        pass
    vars(strict)["level"] = -1
    assert strict.level == 40
    print(loose.level, strict.level)
    print(class_events())
    trace = []
    diagnose(["A", "B"], trace, PortableChannel)
    print(trace)


if __name__ == "__main__":
    main()
