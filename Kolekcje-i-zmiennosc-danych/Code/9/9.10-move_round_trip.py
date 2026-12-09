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


lab = {
    "devices": {
        "T1": {"kind": "termometr", "station": "A"},
        "T2": {"kind": "termometr", "station": "A"},
    },
    "stations": frozenset({"A", "B"}),
    "history": [],
}
before = deepcopy(lab)
print(move(lab, "X", "B"), move(lab, "T1", "C"), move(lab, "T1", "A"))
print("Stan bez zmian:", lab == before)

print(move(lab, "T1", "B"), move(lab, "T1", "A"))
print("Urządzenia:", lab["devices"])
print("Historia:", lab["history"])

empty = {"devices": {}, "stations": lab["stations"], "history": []}
print("Odmowa w pustym magazynie:", move(empty, "T1", "B"), empty["history"])
