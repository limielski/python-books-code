import json

value = {"point": (1, 2), "missing": None, "ready": False}
restored = json.loads(json.dumps(value))
print(restored)
print(type(restored["point"]).__name__)
print(value == restored)
