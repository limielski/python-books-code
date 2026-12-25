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
name, unit = Text.format_name(), Text().unit
assert (name, unit) == ("text", "V")
print(name, unit)


class Later(Source):
    pass


Later.format_name = classmethod(lambda cls: "late")
Later.unit = property(lambda self: "A")
if not isabstract(Later):
    raise AssertionError("Stan zmienił się przed przeliczeniem")
updated = update_abstractmethods(Later)
if updated is not Later or isabstract(Later):
    raise AssertionError("Oczekiwano tej samej, już konkretnej klasy")
instance = Later()
if instance.unit != "A" or Later.format_name() != "late":
    raise AssertionError("Oczekiwano obu dodanych implementacji")
print("Abstrakcyjność przeliczona po jawnej zmianie klasy")
