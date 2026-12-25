from inspect import getmembers, getmembers_static


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 5.4")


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
        check(meter.enumerations == before[1] + 1)
        check(meter.reads - before[0] == (enumerate_members is getmembers))
    check(results["getmembers_static"] is vars(Meter)["reading"])
    check(results["getmembers"] == 7)
    print(first.__name__, "→", second.__name__,
          "odczyty:", meter.reads, "wyliczenia:", meter.enumerations)
