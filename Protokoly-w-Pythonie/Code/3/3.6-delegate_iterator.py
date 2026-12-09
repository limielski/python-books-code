class Batch:
    def __init__(self):
        self._devices = []

    def add(self, device):
        self._devices.append(device)

    def __iter__(self):
        return iter(self._devices)
