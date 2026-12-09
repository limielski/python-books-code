import json

document = json.dumps([
    {"station": "A", "number": 1, "millivolts": 710},
    {"station": "B", "number": 1, "millivolts": 698},
    {"station": "A", "number": 2, "millivolts": 735},
])


def latest(document, station, limit):
    rows = json.loads(document)
    selected = [row for row in rows if row["station"] == station]
    selected.sort(key=lambda row: row["number"], reverse=True)
    return [row["number"] for row in selected[:limit]]


print("Historia A:", latest(document, "A", 2))

first = json.loads(document)
second = json.loads(document)
first.append({"station": "A", "number": 3, "millivolts": 740})
second.append({"station": "A", "number": 4, "millivolts": 748})

saved = json.dumps(first)
print("Po zapisaniu pierwszej kopii:", latest(saved, "A", 3))
saved = json.dumps(second)
print("Po zapisaniu drugiej kopii:", latest(saved, "A", 3))
