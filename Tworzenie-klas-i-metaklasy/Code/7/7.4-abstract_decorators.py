from abc import ABC, abstractmethod, update_abstractmethods
from inspect import isabstract


class Source(ABC):
    @classmethod
    @abstractmethod
    def format_name(cls):
        raise NotImplementedError

    @property
    @abstractmethod
    def unit(self):
        raise NotImplementedError


class Text(Source):
    @classmethod
    def format_name(cls):
        return "text"

    @property
    def unit(self):
        return "V"


assert Source.__abstractmethods__ == frozenset({"format_name", "unit"})
assert Text.__abstractmethods__ == frozenset()
assert Text.format_name() == "text" and Text().unit == "V"
print(Text.format_name(), Text().unit)

class Later(Source):
    pass


Later.format_name = classmethod(lambda cls: "late")
Later.unit = property(lambda self: "A")
assert isabstract(Later)
assert update_abstractmethods(Later) is Later
assert not isabstract(Later) and Later().unit == "A"
print("Abstrakcyjność przeliczona po jawnej zmianie klasy")
