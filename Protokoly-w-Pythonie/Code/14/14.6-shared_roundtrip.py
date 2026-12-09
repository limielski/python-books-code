from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, state):
        pass

    @abstractmethod
    def load(self):
        pass

    def verify_roundtrip(self, state):
        self.save(state)
        return self.load() == state

class MemoryStorage(Storage):
    def __init__(self):
        self._state = None

    def save(self, state):
        self._state = state

    def load(self):
        return self._state

storage = MemoryStorage()
print(storage.verify_roundtrip({"coins": 20}))  # True
