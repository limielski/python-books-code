devices = {
    "T1": {"station": "A", "ready": True},
    "T2": {"station": "B", "ready": True},
    "V1": {"station": "A", "ready": False},
}
report = sorted([(key, row["station"])
                 for key, row in devices.items() if row["ready"]])
devices["T1"]["station"] = "B"
print(report)
print(devices["T1"]["station"])
print(sorted({row["station"] for row in devices.values()}))
