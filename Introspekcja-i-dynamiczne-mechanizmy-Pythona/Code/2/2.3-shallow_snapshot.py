class SensorConfig:
    family = "temperatura"

    def __init__(self, threshold, tags):
        self.threshold = threshold
        self.tags = tags


sensor = SensorConfig(12, ["wzorcowy"])
snapshot = vars(sensor).copy()
assert "family" not in snapshot and sensor.family == "temperatura"

snapshot["threshold"] = 9
assert sensor.threshold == 12
assert snapshot["threshold"] == 9

snapshot["tags"].append("do kontroli")
assert snapshot["tags"] is sensor.tags
assert sensor.tags == ["wzorcowy", "do kontroli"]

report = {"threshold": sensor.threshold, "tags": tuple(sensor.tags)}
sensor.tags.append("po przeglądzie")
assert report == {"threshold": 12, "tags": ("wzorcowy", "do kontroli")}
print("Po zapisie do kopii:", sensor.threshold, snapshot["threshold"])
print("Etykiety w niezależnym raporcie:", report["tags"])
