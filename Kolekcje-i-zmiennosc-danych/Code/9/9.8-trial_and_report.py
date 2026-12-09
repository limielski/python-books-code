from copy import deepcopy

lab = {"devices": {"T1": {"station": "A"}}, "history": []}
trial = deepcopy(lab)
trial["devices"]["T1"]["station"] = "B"
trial["history"].append(("T1", "A", "B"))
print(lab["devices"]["T1"]["station"], lab["history"])
print(trial["devices"]["T1"]["station"], trial["history"])
print(lab["devices"]["T1"] is trial["devices"]["T1"])
