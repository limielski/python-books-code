import json

text = '{\n  "count": }'
try:
    json.loads(text)
except json.JSONDecodeError as error:
    print("Line:", error.lineno)
    print("Column:", error.colno)
    print("Position:", error.pos)
    print("Document unchanged:", error.doc == text)
    print("ValueError:", isinstance(error, ValueError))
