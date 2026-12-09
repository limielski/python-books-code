from types import MappingProxyType


settings = {"unit": "V", "limits": [12, 15]}
snapshot = MappingProxyType(dict(settings))
settings["unit"] = "mV"
settings["limits"].append(18)

print(snapshot["unit"], snapshot["limits"])
print(list(snapshot))

first = frozenset({"unit": "V", "channel": 1}.items())
second = frozenset({"channel": 1, "unit": "V"}.items())
print(first == second, hash(first) == hash(second))
profiles = {first: "profil podstawowy"}
print(profiles[second])
