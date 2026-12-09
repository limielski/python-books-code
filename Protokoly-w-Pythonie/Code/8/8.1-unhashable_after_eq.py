class Device:
    def __init__(self, name):
        self.name = name

    def __eq__(self, other):
        if not isinstance(other, Device):
            return NotImplemented
        return self.name == other.name

device = Device("Stanowisko A")
try:
    readings = {device: ["Smok"]}
except TypeError as exc:
    print(type(exc).__name__)  # TypeError
    print(exc)                 # unhashable type: 'Device'
