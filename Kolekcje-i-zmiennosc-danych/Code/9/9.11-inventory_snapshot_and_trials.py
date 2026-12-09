from copy import deepcopy


def move(lab, key, target):
    if key not in lab["devices"] or target not in lab["stations"]:
        return False
    record = lab["devices"][key]
    source = record["station"]
    if source == target:
        return False
    record["station"] = target
    lab["history"].append((key, source, target))
    return True


def ready_report(lab):
    rows = [
        (identifier, record["kind"], record["value"], record["station"])
        for identifier, record in lab["devices"].items()
        if record["ready"]
    ]
    return sorted(rows, key=lambda row: (-row[2], row[0]))


lab = {
    "devices": {
        "T2": {"kind": "termometr", "value": 8, "ready": True, "station": "B"},
        "T1": {"kind": "termometr", "value": 8, "ready": True, "station": "A"},
    },
    "stations": frozenset({"A", "B"}),
    "history": [("T2", "A", "B")],
}
previous_report = ready_report(lab)
first = deepcopy(lab)
second = deepcopy(lab)

move(first, "T1", "B")
first["devices"]["T1"]["value"] = 4
second["devices"]["T1"]["ready"] = False
second["devices"]["T2"]["ready"] = False
print("Pierwsza próba:", ready_report(first), first["history"])
print("Druga próba:", ready_report(second), second["history"])
print("Oryginał:", ready_report(lab), lab["history"])

lab["devices"]["T1"]["value"] = 12
print("Wcześniejszy raport:", previous_report)
print("Bieżący raport:", ready_report(lab))
