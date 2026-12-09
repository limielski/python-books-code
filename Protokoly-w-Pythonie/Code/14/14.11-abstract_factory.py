from abc import ABC, abstractmethod

class RecordingDevice(ABC):
    @classmethod
    @abstractmethod
    def from_text(cls, text):
        pass

class Device(RecordingDevice):
    def __init__(self, name):
        self.name = name

    @classmethod
    def from_text(cls, text):
        return cls(text.strip())

device = Device.from_text("  Ada  ")
print(device.name)  # Ada
