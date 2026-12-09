from abc import ABC, abstractmethod

class SaveStorage(ABC):
    @abstractmethod
    def save(self, state):
        pass

    @abstractmethod
    def load(self):
        pass

class MemoryStorage(SaveStorage):
    def __init__(self):
        self._state = None

    def save(self, state):
        self._state = state

    def load(self):
        return self._state

storage = MemoryStorage()
storage.save({"device": "Ada", "level": 3})
print(storage.load())
