def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 1.5")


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
check("reading" in names)
check(meter.reads == 0)
print("Po dir zwykłego miernika:", meter.reads)
can_read = hasattr(meter, "reading")
check(can_read)
check(meter.reads == 1)
print("Po hasattr:", meter.reads)

curated = CuratedMeter()
curated.dir_checks = 0
curated_names = dir(curated)
check(curated_names == ["reads", "simulated"])
check(curated.dir_checks == 1 and curated.reads == 0)
check(not hasattr(curated, "simulated"))
reading = curated.reading
check(reading == 12 and curated.reads == 1)
print("Własne __dir__ wykonało się:", curated.dir_checks)
