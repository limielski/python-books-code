class Batch:
    def __init__(self):
        self._devices = []

    def add(self, device, is_alive=True):
        self._devices.append((device, is_alive))

    def __iter__(self):
        # Iterujemy wyłącznie po aktywnych urządzeniach!
        for device, is_alive in self._devices:
            if is_alive:
                yield device
