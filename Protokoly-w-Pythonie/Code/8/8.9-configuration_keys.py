import builtins
from dataclasses import dataclass


@dataclass(frozen=True)
class StationKey:
    lab: str
    number: int


def configuration_key(settings):
    # W tym przykładzie klucze to napisy, a wartości to liczby całkowite.
    frozen_mapping = getattr(builtins, "frozendict", None)
    if frozen_mapping is not None:
        return frozen_mapping(settings)
    return tuple(sorted(settings.items()))


station = StationKey("północ", 7)
configuration = {"limit": 4, "rate": 20}
key = (station, configuration_key(configuration))
cache = {key: "skalibrowano"}
configuration["limit"] = 8
same_values = {"rate": 20, "limit": 4}
same_key = (station, configuration_key(same_values))
assert hash(key) == hash(same_key)
assert cache[same_key] == "skalibrowano"
assert (station, configuration_key(configuration)) not in cache
print(cache[same_key])
