from inspect import getattr_static


def check(condition):
    if not condition:
        raise AssertionError("Niespełniony warunek w próbie 4.2")


class CompactGauge:
    __slots__ = ("value",)


gauge = CompactGauge()
MISSING = object()
descriptor = vars(CompactGauge)["value"]

check(getattr_static(gauge, "value", MISSING) is descriptor)
check(getattr(gauge, "value", MISSING) is MISSING)
gauge.value = None
check(getattr(gauge, "value", MISSING) is None)
check(getattr_static(gauge, "value", MISSING) is descriptor)
del gauge.value
check(getattr(gauge, "value", MISSING) is MISSING)
check(getattr_static(gauge, "value", MISSING) is descriptor)
check(getattr_static(gauge, "absent", MISSING) is MISSING)
print("Deklaracja slotu jest dostępna przed zapisem i po usunięciu")
