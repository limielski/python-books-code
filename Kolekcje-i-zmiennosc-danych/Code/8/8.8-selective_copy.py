state = {"values": [12, 15], "unit": "V"}
trial = state.copy()
trial["values"] = state["values"].copy()
trial["values"].append(18)
print(state, trial)
