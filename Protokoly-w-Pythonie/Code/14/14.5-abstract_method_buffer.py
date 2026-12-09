from abc import ABC, abstractmethod

class Storage(ABC):
    @abstractmethod
    def save(self, data):
        pass

    @abstractmethod
    def load(self):
        pass

class SaveOnly(Storage):
    def save(self, data):
        print("Zapis:", data)

print(sorted(Storage.__abstractmethods__))
print(sorted(SaveOnly.__abstractmethods__))
# ['load', 'save']
# ['load']
