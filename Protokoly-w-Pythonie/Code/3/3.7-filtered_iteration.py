class Batch:
    def __init__(self):
        self._devices = []

    def add(self, device, active=True):
        self._devices.append((device, active))

    def __iter__(self):
        # Iterujemy wyłącznie po aktywnych urządzeniach!
        for device, active in self._devices:
            if active:
                yield device
