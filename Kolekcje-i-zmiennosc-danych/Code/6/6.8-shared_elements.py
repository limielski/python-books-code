records = [{"station": "A", "value": 12}]
selected = [record for record in records]
rows = [(record["station"], record["value"])
        for record in records]
print(selected is records, selected[0] is records[0])
records[0]["value"] = 18
print(selected)
print(rows)
