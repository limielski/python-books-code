def reports(devices):
    by_position = {
        index: device["value"]
        for index, device in enumerate(devices)
        if device["ready"]
    }
    kinds = {device["kind"] for device in devices if device["ready"]}
    return by_position, kinds


devices = [
    {"kind": "termometr", "ready": True, "value": 0},
    {"kind": "higrometr", "ready": False, "value": 2},
    {"kind": "termometr", "ready": True, "value": 8},
]
by_position, kinds = reports(devices)
print(by_position, sorted(kinds))
print(reports([]))
