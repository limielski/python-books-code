from types import MappingProxyType


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 2.2")


class Device:
    network = "LAN"


device = Device()
device.code = "A"
namespace = vars(Device)
snapshot = dict(namespace)
check(isinstance(namespace, MappingProxyType))
check("network" not in vars(device) and device.network == "LAN")

device.network = "LAB"
Device.network = "WAN"
check(device.network == "LAB")
check(namespace["network"] == "WAN")
check(snapshot["network"] == "LAN")

try:
    namespace["network"] = "USB"
except TypeError:
    print("Widok klasy odrzuca zapis klucza")
else:
    raise AssertionError("Oczekiwano TypeError")

del device.network
check(device.network == "WAN")
print("Kopia, odsłonięty atrybut klasy:", snapshot["network"], device.network)
