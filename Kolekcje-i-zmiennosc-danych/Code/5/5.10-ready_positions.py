def ready_rows(devices):
    rows = []
    for position, device in enumerate(devices):
        if device["ready"]:
            rows.append((position, device["kind"], device["value"]))
    return rows


devices = [
    {"kind": "termometr", "value": 8, "ready": True},
    {"kind": "higrometr", "value": 4, "ready": False},
    {"kind": "termometr", "value": 8, "ready": True},
]
rows = ready_rows(devices)
print(rows)
print(list(enumerate(rows)))
devices[0]["value"] = 9
print("Wcześniejszy raport:", rows)
print("Nowy raport:", ready_rows(devices))
print("Pusty wynik:", ready_rows([]))
