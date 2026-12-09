import json

value = {"note": "Łączność"}
escaped = json.dumps(value, ensure_ascii=True)
literal = json.dumps(value, ensure_ascii=False)
print(escaped)
print(literal)
print(json.loads(escaped) == json.loads(literal))
