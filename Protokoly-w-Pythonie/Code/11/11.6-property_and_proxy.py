from inspect import getattr_static


class Meter:
    def __init__(self, charge):
        self.charge = charge

    @property
    def charge(self):
        return self._charge

    @charge.setter
    def charge(self, value):
        if not 0 <= value <= 100:
            raise ValueError("Naładowanie poza zakresem")
        self._charge = value


class ReadProxy:
    def __init__(self, source):
        self._source = source

    def __getattr__(self, name):
        return getattr(self._source, name)


meter = Meter(60)
proxy = ReadProxy(meter)
assert isinstance(getattr_static(meter, "charge"), property)
assert proxy.charge == 60
try:
    meter.charge = -10
except ValueError:
    assert meter.charge == 60
else:
    raise AssertionError("Zapis spoza zakresu został przyjęty")
assert not hasattr(proxy, "temperature")
wrapped = ReadProxy([1, 2])
assert wrapped.__len__() == 2
try:
    len(wrapped)
except TypeError:
    print(proxy.charge, "brak protokołu długości na typie proxy")
else:
    raise AssertionError("Proxy nie powinno dziedziczyć długości")
