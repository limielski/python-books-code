def find_ready(devices, kind):
    for device in devices:
        if device["kind"] == kind and device["ready"]:
            return device
    return None


def count_ready(devices, kind):
    count = 0
    for device in devices:
        if device["kind"] == kind and device["ready"]:
            count += 1
    return count


devices = [
    {"id": "T0", "kind": "termometr", "value": 20, "ready": False},
    {"id": "T1", "kind": "termometr", "value": 2, "ready": True},
    {"id": "T2", "kind": "termometr", "value": 8, "ready": True},
    {"id": "H1", "kind": "higrometr", "value": 3, "ready": True},
]
first = find_ready(devices, "termometr")
print(first["id"], first is devices[1])
print(count_ready(devices, "termometr"))
print(find_ready([], "termometr"), find_ready(devices, "barometr"))
