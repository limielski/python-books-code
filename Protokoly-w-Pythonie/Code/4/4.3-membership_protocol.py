class Batch:
    def __init__(self, devices):
        self._devices = list(devices)

    def __len__(self):
        return len(self._devices)

    def __getitem__(self, index):
        return self._devices[index]

    def __contains__(self, device):
        return device in self._devices

batch = Batch(["Ada", "Borys"])
print("Ada" in batch)
print("Stanowisko C" not in batch)
print(len(batch), batch[0])
