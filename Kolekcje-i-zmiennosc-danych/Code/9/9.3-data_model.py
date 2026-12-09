def new_lab():
    return {
        "devices": {"T1": {"station": "A", "ready": True}},
        "stations": frozenset({"A", "B"}),
        "history": [],
    }


a, b = new_lab(), new_lab()
a["devices"]["T1"]["station"] = "B"
a["history"].append(("T1", "A", "B"))
print(a["history"], b["history"])
print(a["devices"]["T1"] is b["devices"]["T1"])
