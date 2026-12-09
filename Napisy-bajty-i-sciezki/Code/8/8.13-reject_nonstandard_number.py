import json

try:
    json.dumps({"value": float("nan")}, allow_nan=False)
except ValueError:
    print("Niedozwolona liczba JSON")
