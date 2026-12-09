from types import MappingProxyType


class Device:
    network = "LAN"


device = Device()
device.code = "A"
namespace = vars(Device)
snapshot = dict(namespace)
assert isinstance(namespace, MappingProxyType)
assert "network" not in vars(device) and device.network == "LAN"

device.network = "LAB"
Device.network = "WAN"
assert device.network == "LAB"
assert namespace["network"] == "WAN"
assert snapshot["network"] == "LAN"

try:
    namespace["network"] = "USB"
except TypeError:
    print("Widok klasy odrzuca zapis klucza")
else:
    raise AssertionError("Oczekiwano TypeError")

del device.network
assert device.network == "WAN"
print("Kopia, odsłonięty atrybut klasy:", snapshot["network"], device.network)
