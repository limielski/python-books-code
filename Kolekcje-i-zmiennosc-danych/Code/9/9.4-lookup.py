devices = {
    "T1": {"name": "termometr"},
    "T2": {"name": "termometr"},
}
print(devices.get("T1"))
print(devices.get("X"))
print([key for key, row in devices.items()
       if row["name"] == "termometr"])
