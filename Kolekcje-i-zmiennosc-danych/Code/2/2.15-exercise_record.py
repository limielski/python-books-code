defaults = {"unit": "C", "value": 0}
reading = {"station": "D", "value": 18}
record = {**defaults, **reading}
station, value = record["station"], record["value"]
assert (station, value) == ("D", 18)
assert defaults["value"] == 0
assert record.get("quality", "unknown") == "unknown"
print(station, value, record["unit"])
print(defaults)
