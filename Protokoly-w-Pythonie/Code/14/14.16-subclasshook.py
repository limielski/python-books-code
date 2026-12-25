from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, state):
        pass

    @classmethod
    def __subclasshook__(cls, candidate):
        if cls is Storage:
            for base in candidate.__mro__:
                if "save" in base.__dict__:
                    return True
        return NotImplemented

class ExternalStorage:
    def save(self, state):
        self.state = state

print(issubclass(ExternalStorage, Storage))  # True
print(isinstance(ExternalStorage(), Storage))  # True


class Fake:
    save = "tekst"


print(issubclass(Fake, Storage))  # True
print(callable(Fake().save))     # False
