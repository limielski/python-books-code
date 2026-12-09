from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, state):
        pass

class BrokenLegacy:
    pass

Storage.register(BrokenLegacy)
obj = BrokenLegacy()
print(isinstance(obj, Storage))  # True
print(hasattr(obj, "save"))     # False
