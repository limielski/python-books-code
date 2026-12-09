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
assert seen == [(Source, False), (Ready, False)]
assert isabstract(Source) and not isabstract(Ready)
assert Ready().report() == "OK"
print("Hook zarejestrował definicje, ABCMeta rozstrzygnęła abstrakcyjność")
