class Alive:
    def __call__(self, device):
        return device["charge"] > 0

devices = [
    {"name": "Stanowisko A", "charge": 100},
    {"name": "Stanowisko B", "charge": 0},
    {"name": "Stanowisko C", "charge": 35},
]
alive = list(filter(Alive(), devices))
print([device["name"] for device in alive])  # ['Stanowisko A', 'Stanowisko C']
