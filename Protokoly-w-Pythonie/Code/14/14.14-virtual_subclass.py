from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, state):
        pass

class LegacyStorage:
    def save(self, state):
        self.state = state

print(issubclass(LegacyStorage, Storage))  # False
Storage.register(LegacyStorage)
print(issubclass(LegacyStorage, Storage))  # True
print(isinstance(LegacyStorage(), Storage))  # True
