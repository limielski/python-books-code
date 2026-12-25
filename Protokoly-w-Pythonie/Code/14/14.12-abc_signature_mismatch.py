from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, state):
        pass

class BrokenStorage(Storage):
    def save(self):
        print("Niepoprawna sygnatura")

obj = BrokenStorage()  # To się udaje
try:
    obj.save({"charge": 10})
except TypeError:
    print("Błąd ujawnia się podczas wywołania")
