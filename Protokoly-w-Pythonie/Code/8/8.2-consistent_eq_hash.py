class Device:
    def __init__(self, device_id, name):
        self._device_id = device_id
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Device):
            return NotImplemented
        return self._device_id == other._device_id

    def __hash__(self):
        return hash(self._device_id)

first = Device(7, "Stanowisko A")
restored = Device(7, "Stanowisko A z zapisu")
readings = {first: ["Pomiar A"]}
print(first == restored)       # True
print(readings[restored])        # ['Pomiar A']
