import json

data = {"name": "Łączność", "ready": True,
        "reading": None, "values": [12, 15]}
text = json.dumps(data, ensure_ascii=False)
print(type(text).__name__)
print(text)
restored = json.loads(text)
print(restored == data, restored is data)
restored["values"].append(18)
print(data["values"])
