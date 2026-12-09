def measurement(device):
    return device["value"]


def ranking(devices):
    ready = []
    for device in devices:
        if device["ready"]:
            ready.append(device)
    return sorted(ready, key=measurement, reverse=True)


def identifiers(devices):
    result = []
    for device in devices:
        result.append(device["id"])
    return result


a = {"id": "A", "value": 8, "ready": True}
b = {"id": "B", "value": 8, "ready": True}
c = {"id": "C", "value": 3, "ready": True}
d = {"id": "D", "value": 2, "ready": True}
not_ready = {"id": "X", "value": 20, "ready": False}
devices = [d, a, not_ready, b, c]
order = ranking(devices)
print(identifiers(devices))
print(identifiers(order))
print(order is devices, order[0] is a)

repeated = ranking(devices + [a])
print(identifiers(repeated))
print(repeated[0] is repeated[2])
