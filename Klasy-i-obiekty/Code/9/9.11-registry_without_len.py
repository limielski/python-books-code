class Registry:
    def __init__(self):
        self.reservoirs = []

    def add(self, reservoir):
        if any(current is reservoir for current in self.reservoirs):
            return False
        self.reservoirs.append(reservoir)
        return True


registry = Registry()
try:
    print(len(registry))
except TypeError as error:
    print(type(error).__name__)
print(len(registry.reservoirs))
