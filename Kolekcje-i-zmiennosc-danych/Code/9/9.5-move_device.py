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


lab = {"devices": {"T1": {"station": "A"}},
       "stations": frozenset({"A", "B"}), "history": []}
print(move(lab, "T1", "B"), move(lab, "T1", "B"))
print(move(lab, "X", "A"), move(lab, "T1", "C"))
print(lab["devices"], lab["history"])
