from collections.abc import Sequence

class Batch(Sequence):
    def __init__(self, devices):
        self._devices = tuple(devices)

    def __len__(self):
        return len(self._devices)

    def __getitem__(self, index):
        return self._devices[index]

batch = Batch(["Ada", "Stanowisko B", "Ada"])
print(len(batch))           # 3
print(batch[1])            # Stanowisko B
print(list(batch))         # ['Ada', 'Stanowisko B', 'Ada']
print(batch.count("Ada"))   # 2
print(batch.index("Stanowisko B")) # 1
print("Ada" in batch)      # True
