from copy import copy


records = [{"id": "M1", "value": 12}, {"id": "M2", "value": 9}]
trial = copy(records)
trial[0] = {"id": "M1", "value": 7}
trial[1]["value"] = 20

print("Oryginał:", records)
print("Próba:", trial)
print(trial is records, trial[0] is records[0], trial[1] is records[1])
