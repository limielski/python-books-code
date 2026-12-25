from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, state):
        pass

    @abstractmethod
    def load(self):
        pass

class LoggedStorage(Storage):
    def save(self, state):
        print("Zapisywanie:", state)
        self._save_impl(state)

    @abstractmethod
    def _save_impl(self, state):
        pass

class MemoryLoggedStorage(LoggedStorage):
    def __init__(self):
        self._data = None

    def load(self):
        return self._data

    def _save_impl(self, state):
        self._data = state

store = MemoryLoggedStorage()
store.save({"charge": 80})
print(store.load())
