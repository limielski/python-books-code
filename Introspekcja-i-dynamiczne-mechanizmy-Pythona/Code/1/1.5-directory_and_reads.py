class Meter:
    def __init__(self):
        self.reads = 0

    @property
    def reading(self):
        self.reads += 1
        return 12


class CuratedMeter(Meter):
    def __dir__(self):
        self.dir_checks += 1
        return ["simulated", "reads"]


meter = Meter()
names = dir(meter)
assert "reading" in names
assert meter.reads == 0
print("Po dir zwykłego miernika:", meter.reads)
can_read = hasattr(meter, "reading")
assert can_read
assert meter.reads == 1
print("Po hasattr:", meter.reads)

curated = CuratedMeter()
curated.dir_checks = 0
curated_names = dir(curated)
assert curated_names == ["reads", "simulated"]
assert curated.dir_checks == 1 and curated.reads == 0
assert not hasattr(curated, "simulated")
reading = curated.reading
assert reading == 12 and curated.reads == 1
print("Własne __dir__ wykonało się:", curated.dir_checks)
