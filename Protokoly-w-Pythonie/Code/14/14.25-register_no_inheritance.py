from abc import ABC

class Base(ABC):
    def greet(self):
        return "Cześć"

class Foreign:
    pass

Base.register(Foreign)
print(isinstance(Foreign(), Base))  # True
print(hasattr(Foreign(), "greet"))  # False
