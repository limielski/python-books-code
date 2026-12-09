from abc import ABC, ABCMeta, abstractmethod

class UsingABC(ABC):
    @abstractmethod
    def action(self):
        pass

class UsingMeta(metaclass=ABCMeta):
    @abstractmethod
    def action(self):
        pass

print(type(UsingABC) is ABCMeta)   # True
print(type(UsingMeta) is ABCMeta)  # True
