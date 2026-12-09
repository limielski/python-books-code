def make_limit():
    print("Obliczenie wartości domyślnej")
    return 3


settings = {"unit": "V", "limit": 4}
print(settings.get("size", 0), "size" in settings)
print(settings.setdefault("size", 0), "size" in settings)
print(settings.setdefault("limit", make_limit()))
print(settings.popitem())

updates = {"unit": "mV", "channel": 1}
print(settings | updates, settings)
print({**settings, **updates})
settings |= updates
print(settings)
