from abc import ABC

class EmptyContract(ABC):
    def action(self):
        return "Zwykła metoda"

obj = EmptyContract()
print(obj.action())
