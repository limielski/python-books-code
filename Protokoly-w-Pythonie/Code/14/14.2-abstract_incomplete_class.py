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

try:
    storage = MemoryStorage()
except TypeError as error:
    print(type(error).__name__)
    print("Brakuje wymaganej implementacji")
