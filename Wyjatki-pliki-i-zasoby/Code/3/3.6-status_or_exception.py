def find_channel(channels, name):
    if name not in channels:
        return None
    return channels[name]


def require_channel(channels, name):
    return channels[name]


channels = {"U": 0}
print(find_channel(channels, "U"))
print(find_channel(channels, "I"))
try:
    require_channel(channels, "I")
except KeyError:
    print("Required channel missing")
