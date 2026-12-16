from copy import deepcopy

lab = {"T1": {"station": "A", "ready": True},
       "T2": {"station": "A", "ready": True}}
trial = deepcopy(lab)
trial["T2"]["station"] = "B"
report = sorted([(key, row["station"])
                 for key, row in trial.items() if row["ready"]])
print(report)
print([row["station"] for row in lab.values()])
print(len(lab), len(trial))
