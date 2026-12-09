from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, state):
        pass

class MemoryStorage(Storage):
    def save(self, state):
        self.state = state

obj = MemoryStorage()
print(isinstance(obj, Storage))       # True
print(issubclass(MemoryStorage, Storage))  # True
