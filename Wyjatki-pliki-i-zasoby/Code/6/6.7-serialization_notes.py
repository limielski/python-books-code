import json

data = {"report": [12, {"sample": {1, 2}}]}
try:
    json.dumps(data)
except TypeError as error:
    print(type(error).__name__)
    notes = getattr(error, "__notes__", [])
    print("Notes present:", bool(notes))
    for note in notes:
        print(note)

try:
    json.dumps(data["report"][1]["sample"])
except TypeError:
    print("Unsupported value: sample")
