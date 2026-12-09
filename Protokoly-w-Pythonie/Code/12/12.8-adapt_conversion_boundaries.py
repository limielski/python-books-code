from collections.abc import Buffer
from operator import index
from pathlib import Path
from tempfile import TemporaryDirectory


class LineNumber:
    def __init__(self, value):
        self.value = index(value)

    def __index__(self):
        return self.value


class SamplePacket:
    def __init__(self, payload):
        self._data = bytearray(payload)

    def __bytes__(self):
        return bytes(self._data)

    def __buffer__(self, flags):
        return memoryview(self._data)


class SamplePath:
    def __init__(self, directory):
        self.directory = Path(directory)

    def __fspath__(self):
        return str(self.directory / "sample.bin")


packet = SamplePacket(b"abc")
assert isinstance(packet, Buffer)
snapshot = bytes(packet)
with memoryview(packet) as view:
    view[LineNumber(1)] = ord("X")
    assert view.tobytes() == b"aXc"
assert snapshot == b"abc"
with TemporaryDirectory() as directory:
    path = Path(SamplePath(directory))
    path.write_bytes(bytes(packet))
    print(path.name, path.read_bytes())
