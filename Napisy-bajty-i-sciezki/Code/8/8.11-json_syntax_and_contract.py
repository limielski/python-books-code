import json

for text in ('{"warning_count": 2}', '{"warning_count": "2"}',
             '{}', '{'):
    try:
        data = json.loads(text)
    except json.JSONDecodeError:
        print("Błąd składni")
        continue
    count = data.get("warning_count")
    if type(count) is int and count >= 0:
        print("Poprawna wartość")
    else:
        print("Błąd kontraktu")
