from copy import deepcopy

lab = {"devices": {"T1": {"station": "A"}}, "history": []}
before = deepcopy(lab)
key = "X"
if key in lab["devices"]:
    lab["devices"][key]["station"] = "B"
assert lab == before
assert lab["devices"]["T1"] is not before["devices"]["T1"]
print("Odrzucona zmiana: OK")
trial = deepcopy(lab)
trial["devices"]["T1"]["station"] = "B"
assert lab == before
print("Izolacja proby: OK")
