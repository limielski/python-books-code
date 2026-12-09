from inspect import getattr_static


class Meter:
    def __init__(self):
        self.reads = 0

    @property
    def pressure(self):
        self.reads += 1
        raise RuntimeError("Stanowisko jest odłączone")


class RemoteMeter(Meter):
    pass


meter = RemoteMeter()
declared_here = vars(RemoteMeter).get("pressure")
raw = getattr_static(meter, "pressure")
assert declared_here is None
assert raw is vars(Meter)["pressure"]
assert type(raw) is property and meter.reads == 0
print("Właściwość w klasie bazowej, próby odczytu:", meter.reads)

try:
    getattr(meter, "pressure")
except RuntimeError as error:
    print(error)
else:
    raise AssertionError("Getter powinien zgłosić awarię")
assert meter.reads == 1
print("Po świadomej próbie odczytu:", meter.reads)
