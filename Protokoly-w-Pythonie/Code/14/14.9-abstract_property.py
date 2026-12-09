from abc import ABC, abstractmethod

class RecordingDevice(ABC):
    @property
    @abstractmethod
    def name(self):
        pass

class Device(RecordingDevice):
    def __init__(self, nickname):
        self._nickname = nickname

    @property
    def name(self):
        return self._nickname

print(Device("Ada").name)  # Ada
