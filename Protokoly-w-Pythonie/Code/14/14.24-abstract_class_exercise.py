from abc import ABC, abstractmethod

class A(ABC):
    @abstractmethod
    def first(self):
        pass

class B(A):
    def second(self):
        return 2

print(B.__abstractmethods__)
# B()  # Co się stanie po odkomentowaniu?
