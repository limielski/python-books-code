from abc import ABC, ABCMeta, abstractmethod
from inspect import isabstract


seen = []


class Recorded:
    def __init_subclass__(cls, **kwargs):
        super().__init_subclass__(**kwargs)
        seen.append((cls, "__abstractmethods__" in vars(cls)))


class Source(Recorded, ABC):
    @abstractmethod
    def report(self):
        raise NotImplementedError


class Ready(Source):
    def report(self):
        return "OK"


assert type(Source) is ABCMeta
if seen != [(Source, False), (Ready, False)]:
    raise AssertionError("Nieoczekiwany moment zapisu metod abstrakcyjnych")
if not isabstract(Source) or isabstract(Ready):
    raise AssertionError("Tylko Source ma pozostać abstrakcyjna")
result = Ready().report()
assert result == "OK"
print("Hook zarejestrował definicje, ABCMeta rozstrzygnęła abstrakcyjność")
