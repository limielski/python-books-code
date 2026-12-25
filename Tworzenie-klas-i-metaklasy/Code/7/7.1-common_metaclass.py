from abc import ABC, ABCMeta, abstractmethod


events = []


class Named(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        cls = super().__new__(mcls, name, bases, namespace, **kwargs)
        cls.kind = name.lower()
        events.append(("name", name))
        return cls


class Base(metaclass=Named):
    pass


class Contract(ABC):
    @abstractmethod
    def report(self):
        raise NotImplementedError


try:
    class Conflict(Base, Contract):
        events.append(("body", "Conflict"))
except TypeError:
    if events != [("name", "Base")]:
        raise AssertionError("Ciało klasy nie powinno się wykonać")
else:
    raise AssertionError("Oczekiwano konfliktu metaklas")


class Combined(Named, ABCMeta):
    pass


class Partial(Base, Contract, metaclass=Combined):
    pass


class Complete(Partial):
    def report(self):
        return "gotowe"


assert type(Complete) is Combined and Combined.__mro__[:3] == (Combined, Named, ABCMeta)
result = Complete().report()
assert Complete.kind == "complete" and result == "gotowe"
try:
    Partial()
except TypeError:
    print("Ciało odrzuconej definicji nie ruszyło, Partial nie implementuje report")
else:
    raise AssertionError("Abstrakcyjna klasa nie powinna tworzyć instancji")
