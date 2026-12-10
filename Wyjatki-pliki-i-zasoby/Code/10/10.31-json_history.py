import json

document = json.dumps([
    {"station": "A", "number": 1, "millivolts": 710},
    {"station": "B", "number": 1, "millivolts": 698},
    {"station": "A", "number": 2, "millivolts": 735},
])


def latest(document, station, limit):
    rows = json.loads(document)
    numbers = []
    for row in rows:
        if row["station"] == station:
            numbers.append(row["number"])
    numbers.sort(reverse=True)
    return numbers[:limit]


print("Historia A:", latest(document, "A", 2))

first = json.loads(document)
second = json.loads(document)
first.append({"station": "A", "number": 3, "millivolts": 740})
second.append({"station": "A", "number": 4, "millivolts": 748})

saved = json.dumps(first)
print("Po zapisaniu pierwszej kopii:", latest(saved, "A", 3))
saved = json.dumps(second)
print("Po zapisaniu drugiej kopii:", latest(saved, "A", 3))
