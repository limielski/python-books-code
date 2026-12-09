from inspect import getmembers, getmembers_static


class Meter:
    def __init__(self):
        self.reads = 0
        self.enumerations = 0

    @property
    def reading(self):
        self.reads += 1
        return 7

    def __dir__(self):
        self.enumerations += 1
        return ["reading"]


for first, second in (
    (getmembers_static, getmembers),
    (getmembers, getmembers_static),
):
    meter = Meter()
    results = {}
    for enumerate_members in (first, second):
        before = meter.reads, meter.enumerations
        result = dict(enumerate_members(meter))
        results[enumerate_members.__name__] = result["reading"]
        assert meter.enumerations == before[1] + 1
        assert meter.reads - before[0] == (enumerate_members is getmembers)
    assert results["getmembers_static"] is vars(Meter)["reading"]
    assert results["getmembers"] == 7
    print(first.__name__, "→", second.__name__, "odczyty:", meter.reads)
