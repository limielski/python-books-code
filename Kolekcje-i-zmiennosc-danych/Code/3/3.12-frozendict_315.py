settings = {"unit": "V", "limits": [12, 15]}
frozen = frozendict(settings)
settings["unit"] = "mV"
settings["limits"].append(18)

print(frozen["unit"], frozen["limits"])
print(list(frozen))

first = frozendict(unit="V", channel=1)
second = frozendict(channel=1, unit="V")
print(first == second, hash(first) == hash(second))
profiles = {first: "profil podstawowy"}
print(profiles[second])
