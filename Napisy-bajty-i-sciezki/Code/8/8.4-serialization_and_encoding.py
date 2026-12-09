import json

report = {"device": "TEMP", "ready": True, "note": None}
document = json.dumps(report)
payload = document.encode("utf-8")
print(document)
print(type(document).__name__, type(payload).__name__)
