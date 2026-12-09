from collections import ChainMap


defaults = {"limit": 4, "unit": "V"}
session = {"limit": 6}
settings = ChainMap(session, defaults)
snapshot = {**defaults, **session}

print("Początek:", settings["limit"], settings["unit"])
defaults["unit"] = "mV"
print("Po zmianie podstawy:", settings["unit"], snapshot["unit"])

settings["limit"] = 8
print("Limity:", session["limit"], defaults["limit"])
del session["limit"]
print("Po usunięciu nadpisania:", settings["limit"])
