from copy import deepcopy


device = {"id": "M1", "ready": False}
station = {"devices": [device], "selected": device}
trial = deepcopy(station)

print(trial is station, trial["devices"] is station["devices"])
print(trial["devices"][0] is trial["selected"])
print(trial["selected"] is station["selected"])

trial["selected"]["ready"] = True
print(trial["devices"][0]["ready"], station["selected"]["ready"])
station["selected"]["id"] = "M2"
print(trial["selected"]["id"], station["devices"][0]["id"])
