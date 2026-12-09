def report_loop(devices):
    rows = []
    for position, device in enumerate(devices):
        if device["ready"]:
            rows.append((position, device["kind"], device["value"]))
    return rows


def report_short(devices):
    return [
        (position, device["kind"], device["value"])
        for position, device in enumerate(devices)
        if device["ready"]
    ]


first = {"kind": "termometr", "ready": True, "value": 8}
other = {"kind": "higrometr", "ready": False, "value": 0}
devices = [first, other, first]
old = report_loop(devices)
short = report_short(devices)
print(old, short)
print(old == short, old is short)
first["value"] = 9
print("Wcześniej:", short)
print("Teraz:", report_short(devices))
