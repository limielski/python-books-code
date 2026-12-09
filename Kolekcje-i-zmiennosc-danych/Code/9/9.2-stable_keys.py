devices = {
    "T1": {"name": "termometr", "station": "A"},
    "T2": {"name": "termometr", "station": "B"},
}
devices["T1"]["station"] = "B"
print(list(devices))
print(devices["T1"]["station"], devices["T2"]["station"])
print(devices["T1"] is devices["T2"])
