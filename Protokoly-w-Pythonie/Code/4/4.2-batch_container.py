class Batch:
    def __init__(self, name):
        self.name = name
        self._devices = []

    def add(self, device):
        self._devices.append(device)

    def __len__(self):
        return len(self._devices)

    def __getitem__(self, index):
        # Delegujemy obsługę indeksów (w tym wycinków!) bezpośrednio do listy
        return self._devices[index]

    def __setitem__(self, index, value):
        self._devices[index] = value

    def __delitem__(self, index):
        del self._devices[index]


registry = Batch("Kalibracja 01")
registry.add("Stanowisko A")
registry.add("Stanowisko C")
registry.add("Stanowisko B")

print(len(registry))        # 3 (dzięki __len__)
print(registry[0])          # Stanowisko A (dzięki __getitem__)
print(registry[:2])         # Przed zmianą: A i C
registry[1] = "Stanowisko D"       # Zmiana elementu (dzięki __setitem__)
print(registry[0:2])        # ['Stanowisko A', 'Stanowisko D']
